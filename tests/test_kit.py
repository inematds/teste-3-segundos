"""Testes com peças sintéticas (ffmpeg) e IA de mentira. Não gastam cota."""
import contextlib
import io
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from kit import comum, olhar, pronto, teste
from kit.__main__ import main

QUIS = "um bolo de cenoura entregue em casa"


def quieto(f, *a, **k):
    b = io.StringIO()
    with contextlib.redirect_stdout(b), contextlib.redirect_stderr(b):
        r = f(*a, **k)
    return r, b.getvalue()


def imagem(destino, w, h):
    # metade de cima vermelha, resto azul: dá para saber o que o corte pegou
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=blue:s={w}x{h}", "-vf", f"drawbox=0:0:{w}:{min(h, 200)}:red:fill", "-frames:v", "1", str(destino)], check=True)
    return destino


def ia(entendeu, erro=None, vistos=None):
    """IA de mentira: responde como leitor ou como juiz conforme a pergunta."""
    def responde(motor, pedido, imagens=(), limite=0):
        juiz = pedido.startswith("Compare")
        if vistos is not None:
            vistos.append((motor, "juiz" if juiz else "leitor", pedido, len(imagens)))
        if erro == motor and not juiz:
            raise RuntimeError("sem login")
        if juiz:
            return json.dumps({"entendeu": entendeu(pedido) if callable(entendeu) else entendeu, "chegou": "c", "faltou": "f"})
        return json.dumps({"do_que_e": "sobre " + pedido.split("«")[-1][:20], "para_quem_e": "y", "o_que_eu_ganho": "z", "confunde": "nada"})
    return responde


class Base(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.d = Path(t.name)

    def com(self, falsa, *cmd, prontos=("codex", "claude")):
        with mock.patch.object(teste, "perguntar", side_effect=falsa), mock.patch.object(teste, "motores_prontos", return_value=list(prontos)):
            return quieto(main, list(map(str, cmd)))


class Olhar(Base):
    def test_texto_so_a_primeira_frase_ate_12_palavras(self):
        self.assertEqual(olhar.comeco("# Bolo hoje. Segunda frase."), ("Bolo hoje.", False))
        txt, cortou = olhar.comeco(" ".join(f"p{i}" for i in range(30)))
        self.assertTrue(cortou)
        self.assertEqual(len(txt.split()), 12)
        with self.assertRaises(SystemExit):
            olhar.comeco("  \n")

    def test_pagina_comprida_fica_so_com_o_topo(self):
        f = imagem(self.d / "p.png", 1366, 5000)
        img, _, avisos = olhar.preparar(f, "pagina", self.d / "o")
        self.assertEqual(olhar.tamanho(img), (640, 360))
        self.assertTrue(avisos)

    def test_celular_e_imagem_nao_sao_cortados(self):
        w, h = olhar.tamanho(olhar.preparar(imagem(self.d / "c.png", 390, 800), "celular", self.d / "a")[0])
        self.assertEqual((w, h), (312, 640))
        self.assertEqual(olhar.tamanho(olhar.preparar(imagem(self.d / "i.png", 300, 300), "imagem", self.d / "b")[0]), (300, 300))

    def test_video_vira_quatro_quadros(self):
        v = self.d / "v.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=180x320:r=10:d=4", "-pix_fmt", "yuv420p", str(v)], check=True)
        w, h = olhar.tamanho(olhar.preparar(v, "video", self.d / "v")[0])
        self.assertGreater(w, 4 * 400)
        self.assertFalse(list((self.d / "v").glob("q?.png")))

    def test_tipo_pelo_arquivo(self):
        self.assertEqual([olhar.tipo_da(x) for x in ("a.MP4", "b.png", "c.txt")], ["video", "imagem", "texto"])
        with self.assertRaises(SystemExit):
            olhar.tipo_da("a.pdf")


class Testar(Base):
    def test_estranho_nunca_recebe_o_que_voce_quis_dizer(self):
        vistos = []
        r, _ = self.com(ia(True, vistos=vistos), "testar", "--texto", "Bolo na sua porta", "--quis-dizer", QUIS)
        self.assertEqual(r, 0)
        for motor, papel, pedido, _ in vistos:
            self.assertEqual(QUIS in pedido, papel == "juiz")

    def test_uma_le_e_a_outra_compara(self):
        vistos = []
        self.com(ia(True, vistos=vistos), "testar", "--texto", "Bolo", "--quis-dizer", QUIS)
        self.assertEqual(sorted((m, p) for m, p, *_ in vistos), [("claude", "juiz"), ("claude", "leitor"), ("codex", "juiz"), ("codex", "leitor")])
        vistos.clear()
        self.com(ia(True, vistos=vistos), "testar", "--texto", "Bolo", "--quis-dizer", QUIS, prontos=["claude"])
        self.assertEqual([m for m, *_ in vistos], ["claude", "claude"])

    def test_um_nao_basta_para_nao_passar(self):
        n = iter([True, False])
        r, txt = self.com(ia(lambda _: next(n)), "testar", "--texto", "Bolo", "--quis-dizer", QUIS)
        self.assertEqual(r, 1)
        self.assertIn("NÃO PASSOU: 1 de 2", txt)

    def test_ia_muda_nao_aprova(self):
        r, txt = self.com(ia(True, erro="codex"), "testar", "--texto", "Bolo", "--quis-dizer", QUIS)
        self.assertEqual(r, 2)
        self.assertIn("NÃO TESTADO", txt)

    def test_juiz_sem_sim_ou_nao_nao_aprova(self):
        self.assertEqual(self.com(ia("true"), "testar", "--texto", "Bolo", "--quis-dizer", QUIS)[0], 2)

    def test_json_quebrado_ganha_uma_nova_tentativa(self):
        boa = ia(True)
        for quebradas, saida in ((1, 0), (2, 2)):
            falhas = iter(["{quebrado"] * quebradas)
            r, _ = self.com(lambda *a, **k: next(falhas, None) or boa(*a, **k), "testar", "--texto", "Bolo", "--quis-dizer", QUIS, prontos=["claude"])
            self.assertEqual(r, saida)

    def test_imagem_vai_reduzida_e_guarda(self):
        vistos = []
        r, _ = self.com(ia(True, vistos=vistos), "testar", imagem(self.d / "capa.png", 1280, 720), "--quis-dizer", QUIS, "--guardar", self.d / "g")
        self.assertEqual((r, [n for *_, n in vistos if n]), (0, [1, 1]))
        self.assertEqual(json.loads((self.d / "g/capa.json").read_text())["resultado"], "PASSOU")

    def test_entradas_erradas(self):
        for cmd in (["testar", "--quis-dizer", QUIS], ["testar", "--texto", "x", "--quis-dizer", "bolo"], ["testar", "nao-existe.png", "--quis-dizer", QUIS]):
            with self.assertRaises(SystemExit):
                self.com(ia(True), *cmd)


class AntesDepois(Base):
    def rodar(self, regra, **k):
        return self.com(ia(regra, **k), "comparar", "Doçura em movimento", "Bolo na sua porta", "--texto", "--quis-dizer", QUIS, "--guardar", self.d)

    def test_melhorou_igual_piorou(self):
        for regra, palavra, saida in ((lambda p: "Bolo" in p, "MELHOROU: antes 0 de 2, depois 2 de 2", 0), (True, "IGUAL", 0), (False, "IGUAL", 1), (lambda p: "Doç" in p, "PIOROU", 1)):
            r, txt = self.rodar(regra)
            self.assertEqual(r, saida)
            self.assertIn(palavra, txt)
        self.assertEqual(json.loads((self.d / "antes-depois.json").read_text())["conclusao"], "piorou")

    def test_sem_resposta_nao_compara(self):
        r, txt = self.rodar(True, erro="claude")
        self.assertEqual(r, 2)
        self.assertIn("SEM COMPARAÇÃO", txt)


class Mao(Base):
    def test_preparar_nao_chama_ia(self):
        with mock.patch.object(teste, "perguntar", side_effect=AssertionError("não devia chamar a IA")):
            r, txt = quieto(main, ["preparar", str(imagem(self.d / "x.png", 800, 600)), str(self.d / "m")])
        self.assertEqual(r, 0)
        self.assertTrue((self.d / "m/olhar.jpg").exists() and (self.d / "m/pergunta.txt").exists())


class Conversa(Base):
    def chama(self, motor):
        visto = {}
        (self.d / "auth.json").write_text("{}")
        amb = {"OPENAI_API_KEY": "x", "ANTHROPIC_API_KEY": "y", "CODEX_HOME": str(self.d)}

        def roda(cmd, **k):
            visto.update(cmd=cmd, env=k["env"], sala=[p.name for p in Path(k["cwd"]).iterdir()], casa=sorted(p.name for p in Path(k["env"]["CODEX_HOME"]).iterdir()))
            if motor == "codex":
                Path(cmd[cmd.index("-o") + 1]).write_text("oi")
            return subprocess.CompletedProcess(cmd, 0, "oi", "")
        peca = self.d / "bolo-de-cenoura.png"
        peca.write_bytes(b"x")
        with mock.patch.dict("os.environ", amb), mock.patch.object(comum.shutil, "which", return_value="/x"), mock.patch.object(comum.subprocess, "run", side_effect=roda):
            self.assertEqual(comum.perguntar(motor, "oi", [peca]), "oi")
        self.assertFalse({"OPENAI_API_KEY", "ANTHROPIC_API_KEY"} & set(visto["env"]))
        self.assertEqual(visto["sala"], ["imagem-1.png"])   # nem o nome do arquivo dá pista
        return visto

    def test_codex_sem_instrucoes_pessoais(self):
        (self.d / "AGENTS.md").write_text("eu sou o dono")
        self.assertEqual(self.chama("codex")["casa"], ["auth.json"])

    def test_claude_sem_instrucoes_pessoais(self):
        self.assertIn("--safe-mode", self.chama("claude")["cmd"])

    def test_json_no_meio_do_texto(self):
        self.assertEqual(comum.extrai_json('claro!\n```json\n{"a": {"y": 1}}\n```')["a"]["y"], 1)
        with self.assertRaises(ValueError):
            comum.extrai_json("não sei")


class Pronto(Base):
    def test_guarda_so_quem_responde(self):
        ias = self.d / "ias.json"

        def pergunta(motor, *a, **k):
            if motor == "codex":
                raise RuntimeError("sem assinatura")
            return "ok"
        with mock.patch.object(pronto, "IAS", ias), mock.patch.object(comum, "IAS", ias), mock.patch.object(comum.shutil, "which", return_value="/x"):
            with mock.patch.object(pronto, "perguntar", side_effect=pergunta):
                self.assertEqual(quieto(pronto.conferir)[0], 0)
                self.assertEqual(comum.motores_prontos(), ["claude"])
            with mock.patch.object(pronto, "perguntar", side_effect=RuntimeError("fora")):
                self.assertEqual(quieto(pronto.conferir)[0], 1)


if __name__ == "__main__":
    unittest.main()
