"""python3 -m kit <comando>. Veja o README."""
import argparse
import shutil
import sys
import tempfile
from pathlib import Path

from . import pronto, teste
from .olhar import MOSTRA, TIPOS, preparar, tipo_da


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m kit", description="Um estranho entende a sua peça em 3 segundos?")
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("pronto", help="confere Python, FFmpeg e se a sua IA responde (faça antes de tudo)")
    t = s.add_parser("testar", help="testa uma peça: vídeo, imagem, print de página ou texto")
    t.add_argument("peca", nargs="?")
    t.add_argument("--texto", help="a frase a testar, em vez de um arquivo")
    c = s.add_parser("comparar", help="testa duas versões da mesma peça: antes e depois")
    c.add_argument("antes")
    c.add_argument("depois")
    c.add_argument("--texto", action="store_true", help="antes e depois são frases, não arquivos")
    for x in (t, c):
        x.add_argument("--quis-dizer", required=True, help="o que a pessoa deveria entender, em uma frase (o estranho não recebe isto)")
        x.add_argument("--leitor", choices=["codex", "claude"], help="usa só uma IA; padrão: todas as que respondem")
        x.add_argument("--guardar", metavar="PASTA", help="grava o resultado em JSON nesta pasta")
    m = s.add_parser("preparar", help="sem gastar IA: grava o que o estranho vê e a pergunta, para você testar à mão")
    m.add_argument("peca")
    m.add_argument("pasta")
    for x in (t, c, m):
        x.add_argument("--tipo", choices=TIPOS, help="pagina = print do computador; celular = print do celular; o resto sai do arquivo")
    a = p.parse_args(argv)

    if a.cmd == "pronto":
        return pronto.conferir()
    if a.cmd == "preparar":
        if not Path(a.peca).is_file():
            p.error(f"não achei {a.peca}")
        tipo = a.tipo or tipo_da(a.peca)
        _, texto, avisos = preparar(a.peca, tipo, a.pasta)
        alvo = Path(a.pasta) / "pergunta.txt"
        alvo.write_text(teste.LEITOR.format(mostra=MOSTRA[tipo], texto=f"\n«{texto}»" if texto else "") + "\n", encoding="utf-8")
        for av in avisos:
            print("aviso:", av)
        print(f"pronto: abra uma conversa NOVA, cole {alvo}" + ("" if texto else f" e anexe {Path(a.pasta) / 'olhar.jpg'}"))
        return 0
    quis = a.quis_dizer.strip()
    if len(quis.split()) < 4:
        p.error("--quis-dizer precisa de uma frase inteira: o que a pessoa ganha ou o que a peça oferece")
    leitores = [a.leitor] if a.leitor else None
    if a.leitor and not shutil.which(a.leitor):
        p.error(f"o {a.leitor} não está instalado")
    with tempfile.TemporaryDirectory(prefix="t3s-") as tmp:
        def arquivo(nome, frase):
            f = Path(tmp) / f"{nome}.txt"
            f.write_text(frase, encoding="utf-8")
            return f
        if a.cmd == "testar":
            if bool(a.peca) == bool(a.texto):
                p.error("diga um arquivo OU use --texto \"a sua frase\"")
            peca = arquivo("frase", a.texto) if a.texto else a.peca
            r = teste.testar(peca, quis, "texto" if a.texto else a.tipo, leitores)
            fim = teste.mostrar(r)
            teste.salvar(a.guardar, Path(peca).stem, r)
            return fim
        pecas = [arquivo("antes", a.antes), arquivo("depois", a.depois)] if a.texto else [a.antes, a.depois]
        rs = [teste.testar(x, quis, "texto" if a.texto else a.tipo, leitores) for x in pecas]
        for r in rs:
            teste.mostrar(r)
        fim, saida = teste.antes_depois(*rs)
        teste.salvar(a.guardar, "antes-depois", {"conclusao": fim, "antes": rs[0], "depois": rs[1]})
        return saida


if __name__ == "__main__":
    sys.exit(main())
