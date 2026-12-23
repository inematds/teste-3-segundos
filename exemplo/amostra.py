"""A amostra do INEMA. A lista e o que cada peça quis dizer foram escritos ANTES de rodar (veja o git log).
A frase sai do README de cada projeto e é a mesma no antes e no depois.
Uso, da raiz do repositório: python3 -m exemplo.amostra [pasta de saída]   (gasta cota: 4 chamadas por peça)"""
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from kit import teste
from kit.comum import gravar

P = Path(__file__).parent / "pecas"
PARES = {   # páginas e frases do INEMA que foram reescritas depois de uma crítica
    "ia-sem-estrago": ("pagina", "Você deixa a IA (Claude Code) trabalhar sozinha sem que ela apague ou estrague o que não tem volta."),
    "inemaccbot": ("pagina", "Este kit instala num servidor um bot de Telegram que produz vídeos, com os sistemas de vídeo já prontos."),
    "dez-dimensoes": ("pagina", "Esta página mostra o que é certo e o que é errado no vídeo das 10 dimensões que viralizou."),
    "apps-do-claude": ("pagina", "O Claude agora cria aplicativos no seu computador, e este kit ajuda a escolher quais valem a pena."),
    "prova": ("texto", "O seu agente de IA só vai dizer que terminou depois de provar que terminou."),
}
FRASES = {"prova": ("IA com prova", "Seu agente só vai dizer pronto depois de provar")}
IMAGENS = {   # banners de guias no ar
    "confere-link": "Você descobre se um link recebido por mensagem é falso, com letras trocadas.",
    "carrossel-z": "Você usa a IA para transformar uma ideia em um carrossel de imagens que responde à pergunta da capa.",
    "espera-sem-voce": "Você pede um trabalho longo à IA, sai de perto e recebe um aviso quando termina.",
    "cabe-no-orcamento": "Um simulador grátis mostra se uma despesa cabe no seu orçamento e como pagar.",
}


def main(saida):
    with tempfile.TemporaryDirectory() as tmp:
        tarefas = {}
        for nome, (tipo, quis) in PARES.items():
            for i, v in enumerate(("antes", "depois")):
                arq = P / f"pagina-{nome}-{v}.jpg"
                if tipo == "texto":
                    arq = Path(tmp) / f"{nome}-{v}.txt"
                    arq.write_text(FRASES[nome][i], encoding="utf-8")
                tarefas[f"{nome}-{v}"] = (arq, quis, tipo)
        for nome, quis in IMAGENS.items():
            tarefas[f"imagem-{nome}"] = (P / f"imagem-{nome}.jpg", quis, "imagem")
        with ThreadPoolExecutor(5) as ex:
            rs = dict(zip(tarefas, ex.map(lambda t: teste.testar(*t), tarefas.values())))
    for nome, r in rs.items():
        gravar(Path(saida) / f"{nome}.json", r)
        print(f"{nome:26} {r['resultado']:12} {teste.entenderam(r)} de {len(r['leituras'])}")
    for nome in PARES:
        print(f"\n### {nome}", end="")
        teste.antes_depois(rs[f"{nome}-antes"], rs[f"{nome}-depois"])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "trabalho/amostra")
