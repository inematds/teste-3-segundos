"""O que cabe em 3 segundos: transforma a peça no que o estranho vai ver."""
import re
from pathlib import Path

from .comum import precisa, rodar

VIDEOS = {".mp4", ".mov", ".mkv", ".webm", ".m4v"}
IMAGENS = {".jpg", ".jpeg", ".png", ".webp"}
TIPOS = ("video", "imagem", "pagina", "celular", "texto")
LADO = 640       # px do lado maior: a letra miúda some, como num olhar rápido
PALAVRAS = 12    # umas 240 palavras por minuto dão 12 em 3 segundos
DOBRA = {"pagina": 9 / 16, "celular": 2.1}   # altura ÷ largura do que aparece antes de rolar

MOSTRA = {
    "video": "Estas são imagens dos 3 primeiros segundos de um vídeo curto, em ordem, da esquerda para a direita.",
    "imagem": "Esta é uma imagem que passou na sua frente por 3 segundos (pode ser uma capa, um anúncio ou um folheto).",
    "pagina": "Este é o topo de uma página da internet, no computador, visto por 3 segundos, sem rolar.",
    "celular": "Este é o topo de uma página da internet, no celular, visto por 3 segundos, sem rolar.",
    "texto": "Este é o começo de um texto. Você leu só isto, em 3 segundos:",
}


def tipo_da(peca):
    ext = Path(peca).suffix.lower()
    if ext in VIDEOS:
        return "video"
    if ext in IMAGENS:
        return "imagem"
    if ext in (".txt", ".md"):
        return "texto"
    raise SystemExit(f"não sei abrir {peca}. Aceito vídeo, imagem (jpg, png, webp) e texto (.txt).")


def comeco(texto):
    """A 1ª frase, até 12 palavras. Devolve (o que coube, cortou?)."""
    limpo = re.sub(r"\s+", " ", re.sub(r"^[#>*\s-]+", "", texto.strip()))
    if not limpo:
        raise SystemExit("o texto está vazio")
    frase = re.split(r"(?<=[.!?…])\s", limpo)[0]
    pal = frase.split(" ")
    return " ".join(pal[:PALAVRAS]) + ("…" if len(pal) > PALAVRAS else ""), len(pal) > PALAVRAS


def tamanho(img):
    precisa("ffprobe")
    s = rodar(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0:s=x", img])
    w, h = re.findall(r"\d+", s)[:2]
    return int(w), int(h)


def preparar(peca, tipo, destino):
    """Grava em destino o que o estranho vê. Devolve (imagem ou None, texto, avisos)."""
    destino = Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    if tipo == "texto":
        txt, cortou = comeco(Path(peca).read_text(encoding="utf-8"))
        return None, txt, [f"a primeira frase tem mais de {PALAVRAS} palavras: em 3 segundos, o resto não é lido"] if cortou else []
    precisa("ffmpeg")
    saida, avisos = destino / "olhar.jpg", []
    if tipo == "video":
        for n, t in enumerate((0.1, 1.0, 1.9, 2.8)):
            rodar(["ffmpeg", "-v", "error", "-y", "-ss", t, "-i", peca, "-frames:v", "1", "-vf", "scale=400:-2", destino / f"q{n}.png"])
        qs = sorted(destino.glob("q?.png"))
        if not qs:
            raise SystemExit(f"não consegui tirar imagens de {peca}")
        rodar(["ffmpeg", "-v", "error", "-y", "-i", destino / "q%d.png", "-vf", f"tile={len(qs)}x1:padding=6", "-frames:v", "1", "-q:v", "3", saida])
        for q in qs:
            q.unlink()
        return saida, "", avisos
    w, h = tamanho(peca)
    corte = ""
    if tipo in DOBRA and h > w * DOBRA[tipo] * 1.05:
        corte = f"crop={w}:{int(w * DOBRA[tipo])}:0:0,"
        h = int(w * DOBRA[tipo])
        avisos.append("o print era comprido: usei só o que aparece antes de rolar")
    esc = f"scale={LADO}:-2" if w >= h else f"scale=-2:{LADO}"
    if max(w, h) <= LADO:
        esc = "null"
    rodar(["ffmpeg", "-v", "error", "-y", "-i", peca, "-vf", corte + esc, "-frames:v", "1", "-q:v", "3", saida])
    return saida, "", avisos
