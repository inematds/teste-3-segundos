"""Passo 0: o que falta nesta máquina? Pergunta de verdade a cada IA, porque instalada não é o mesmo que com acesso."""
import shutil
import sys

from .comum import IAS, gravar, perguntar


def conferir():
    faltas, respondem = [], []

    def linha(ok, texto, conserto=""):
        print(f"  {'ok   ' if ok else 'FALTA'} {texto}" + (f" → {conserto}" if not ok and conserto else ""))
        return ok

    if not linha(sys.version_info >= (3, 10), f"Python {sys.version.split()[0]}", "instale o Python 3.10 ou mais novo"):
        faltas.append("Python")
    ffmpeg = linha(all(shutil.which(p) for p in ("ffmpeg", "ffprobe")), "FFmpeg", "instale o FFmpeg (https://ffmpeg.org) para testar imagem, página e vídeo")
    for ia in ("codex", "claude"):
        if not shutil.which(ia):
            print(f"  -     {ia}: não instalado")
            continue
        try:
            r = perguntar(ia, "Responda só: ok", limite=120)
            if r.lower().strip(" .!*`\"'") != "ok":   # aviso de login também sai sem código de erro
                raise RuntimeError(r)
            respondem.append(ia)
            linha(True, f"{ia}: respondeu pela sua assinatura")
        except RuntimeError as e:
            linha(False, f"{ia}: instalado, mas não respondeu ({str(e)[-160:]})", f"entre com a sua conta (abra o {ia} uma vez); se você não assina, ignore")
    gravar(IAS, {"respondem": respondem})
    if not respondem:
        faltas.append("uma IA que responda (codex ou claude no terminal)")
    if faltas:
        print("AINDA NÃO: falta " + ", ".join(faltas))
        return 1
    print("PRONTO: o kit vai usar " + " e ".join(respondem) + ("" if ffmpeg else " (sem o FFmpeg, só texto)"))
    return 0
