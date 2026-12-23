"""Funções comuns: ffmpeg, JSON e a chamada da IA pela assinatura (Codex ou Claude Code)."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

IAS = Path("trabalho/ias.json")   # gravado pelo `kit pronto`
CHAVES = ("OPENAI_API_KEY", "CODEX_API_KEY", "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN")


def precisa(*programas):
    for p in programas:
        if not shutil.which(p):
            sys.exit(f"falta o {p}. Instale e rode de novo (para testar só um texto, ele não é necessário).")


def rodar(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True)
    if r.returncode:
        sys.exit(f"comando falhou: {' '.join(map(str, cmd))[:300]}\n{r.stderr.decode(errors='replace')[-1200:]}")
    return r.stdout.decode(errors="replace")


def gravar(caminho, dados):
    p = Path(caminho)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def extrai_json(texto):
    """Último objeto JSON da resposta da IA (ela às vezes escreve algo em volta)."""
    dec, achado, i = json.JSONDecoder(), None, 0
    while (i := texto.find("{", i)) >= 0:
        try:
            obj, n = dec.raw_decode(texto[i:])
        except json.JSONDecodeError:
            i += 1
            continue
        achado, i = obj, i + n
    if not isinstance(achado, dict):
        raise ValueError("a IA não devolveu JSON: " + texto[-300:])
    return achado


def motores_prontos():
    """As IAs que responderam no `kit pronto` (sem ele, as instaladas)."""
    achados = [m for m in ("codex", "claude") if shutil.which(m)]
    if IAS.is_file():
        try:
            achados = [m for m in json.loads(IAS.read_text(encoding="utf-8")).get("respondem", []) if m in achados] or achados
        except json.JSONDecodeError:
            pass
    if not achados:
        sys.exit("não achei o codex nem o claude. Instale um deles e entre com a sua assinatura.")
    return achados


def _casa_limpa(env, tmp):
    """Codex sem o AGENTS.md pessoal: uma pasta de configuração vazia, só com o login. Senão o 'estranho' já conhece você."""
    login = Path(env.get("CODEX_HOME") or Path.home() / ".codex") / "auth.json"
    if login.is_file():
        casa = Path(tmp) / "casa"
        casa.mkdir()
        try:
            (casa / "auth.json").symlink_to(login.resolve())
        except OSError:   # Windows sem permissão de atalho: segue com a pasta normal
            return
        env["CODEX_HOME"] = str(casa)


def perguntar(motor, pedido, imagens=(), limite=420):
    """Uma conversa NOVA e vazia no Codex ou no Claude Code, pela assinatura. Devolve o texto da resposta."""
    if motor not in ("codex", "claude"):
        raise RuntimeError(f"motor desconhecido: {motor} (use codex ou claude)")
    if not shutil.which(motor):
        raise RuntimeError(f"o {motor} não está instalado")
    # sem chave de API no ambiente: os dois programas usam só o login da assinatura
    env = {k: v for k, v in os.environ.items() if k not in CHAVES}
    modelo = os.environ.get(f"TESTE3S_{motor.upper()}_MODELO", "")
    with tempfile.TemporaryDirectory(prefix="t3s-") as raiz:   # pasta vazia e sem o nome do arquivo: o leitor não vê pista
        tmp = Path(raiz) / "sala"
        tmp.mkdir()
        copias = []
        for n, img in enumerate(imagens, 1):
            destino = tmp / f"imagem-{n}{Path(img).suffix}"
            shutil.copy(img, destino)
            copias.append(destino)
        saida = Path(raiz) / "resposta.txt"
        if motor == "codex":
            _casa_limpa(env, raiz)
            cmd = ["codex", "exec", "--skip-git-repo-check", "--ephemeral", "-s", "read-only", "-C", str(tmp), "-o", str(saida)]
            cmd += ["-m", modelo] if modelo else []
            for c in copias:
                cmd += ["-i", str(c)]
            cmd += ["-"]
        else:
            if copias:
                pedido += "\n\nAbra com a ferramenta Read, antes de responder: " + ", ".join(map(str, copias))
            cmd = ["claude", "-p", "--safe-mode", "--no-session-persistence", "--tools", "Read", "--allowedTools", "Read", "--output-format", "text"]
            cmd += ["--model", modelo] if modelo else []
        try:
            r = subprocess.run(cmd, input=pedido, capture_output=True, text=True, cwd=tmp, env=env, timeout=limite)
        except subprocess.TimeoutExpired:
            raise RuntimeError(f"o {motor} passou de {limite} s")
        texto = saida.read_text(encoding="utf-8") if motor == "codex" and saida.exists() else r.stdout
        if r.returncode or not texto.strip():
            raise RuntimeError(f"o {motor} falhou: {(r.stderr or r.stdout)[-300:]}")
        return re.sub(r"\x1b\[[0-9;]*m", "", texto).strip()
