"""O teste: um estranho olha por 3 segundos, diz o que entendeu, e só depois alguém compara com o que você quis dizer."""
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .comum import extrai_json, gravar, motores_prontos, perguntar
from .olhar import MOSTRA, preparar, tipo_da

LEITOR = """{mostra}{texto}
Você não sabe nada sobre isto e não conhece quem fez. Responda em português simples, sem adivinhar além do que se vê, só com JSON:
{{"do_que_e": "uma frase", "para_quem_e": "uma frase", "o_que_eu_ganho": "uma frase", "confunde": "uma frase, ou nada"}}
Se não der para saber, escreva "não dá para saber"."""

JUIZ = """Compare o que uma pessoa entendeu com o que o autor quis dizer.
O QUE O AUTOR QUIS DIZER: {quis_dizer}
O QUE A PESSOA ENTENDEU EM 3 SEGUNDOS:
- do que é: {do_que_e}
- para quem é: {para_quem_e}
- o que ganha: {o_que_eu_ganho}
A pessoa entendeu? Se ela só acertou o tema geral e errou o que o autor quer dizer, a resposta é false.
Responda só com JSON: {{"entendeu": true ou false, "chegou": "o que a pessoa pegou, em uma frase", "faltou": "o que se perdeu, em uma frase, ou nada"}}"""

CAMPOS = ("do_que_e", "para_quem_e", "o_que_eu_ganho", "confunde")


def _json(motor, pedido, imagens=()):
    """Resposta malformada ganha UMA conversa nova; a pergunta é a mesma."""
    try:
        return extrai_json(perguntar(motor, pedido, imagens))
    except ValueError:
        return extrai_json(perguntar(motor, pedido, imagens))


def _uma(leitor, juiz, pedido, imagens, quis_dizer):
    try:
        bruto = _json(leitor, pedido, imagens)
        leitura = {c: str(bruto.get(c) or "").strip() for c in CAMPOS}
        if not leitura["do_que_e"]:
            raise ValueError("a leitura veio vazia")
        v = _json(juiz, JUIZ.format(quis_dizer=quis_dizer, **{c: leitura[c] for c in CAMPOS[:3]}))
        if not isinstance(v.get("entendeu"), bool):
            raise ValueError("quem compara não respondeu sim ou não")
    except (RuntimeError, ValueError) as e:
        return {"leitor": leitor, "juiz": juiz, "erro": str(e)}
    return {"leitor": leitor, "juiz": juiz, **leitura, "entendeu": v["entendeu"], "chegou": str(v.get("chegou", "")), "faltou": str(v.get("faltou", ""))}


def testar(peca, quis_dizer, tipo=None, leitores=None):
    """Um estranho por IA disponível. Havendo duas, uma lê e a outra compara. Devolve o resultado; não imprime."""
    if not Path(peca).is_file():
        raise SystemExit(f"não achei {peca}")
    tipo = tipo or tipo_da(peca)
    prontos = motores_prontos()
    leitores = leitores or prontos
    with tempfile.TemporaryDirectory(prefix="t3s-") as tmp:
        img, texto, avisos = preparar(peca, tipo, tmp)
        pedido = LEITOR.format(mostra=MOSTRA[tipo], texto=f"\n«{texto}»" if texto else "")
        with ThreadPoolExecutor(len(leitores)) as ex:
            fut = [ex.submit(_uma, m, next((j for j in prontos if j != m), m), pedido, [img] if img else [], quis_dizer) for m in leitores]
            leituras = [f.result() for f in fut]
    if any("erro" in x for x in leituras):
        resultado = "NÃO TESTADO"   # IA que não respondeu nunca conta como aprovação
    else:
        resultado = "PASSOU" if all(x["entendeu"] for x in leituras) else "NÃO PASSOU"
    return {"peca": Path(peca).name, "tipo": tipo, "quis_dizer": quis_dizer, "resultado": resultado, "avisos": avisos,
            **({"texto_visto": texto} if texto else {}), "leituras": leituras}


SAIDA = {"PASSOU": 0, "NÃO PASSOU": 1, "NÃO TESTADO": 2}


def entenderam(r):
    return sum(x.get("entendeu") is True for x in r["leituras"])


def mostrar(r):
    print(f"\n{r['peca']} ({r['tipo']})\nVocê quis dizer: {r['quis_dizer']}")
    if r.get("texto_visto"):
        print(f"O estranho leu: {r['texto_visto']}")
    for a in r["avisos"]:
        print("aviso:", a)
    for x in r["leituras"]:
        print(f"\nEstranho ({x['leitor']}):")
        if "erro" in x:
            print("  não respondeu:", x["erro"])
            continue
        print(f"  do que é:      {x['do_que_e']}\n  para quem é:   {x['para_quem_e']}\n  o que ganha:   {x['o_que_eu_ganho']}\n  o que confunde: {x['confunde']}")
        print(f"  comparação ({x['juiz']}): {'entendeu' if x['entendeu'] else 'não entendeu'}. Chegou: {x['chegou']} Faltou: {x['faltou']}")
    print(f"\n{r['resultado']}: {entenderam(r)} de {len(r['leituras'])} entenderam")
    return SAIDA[r["resultado"]]


def antes_depois(antes, depois):
    """Compara dois resultados. Só diz que melhorou quando mais estranhos entenderam."""
    print("\nANTES × DEPOIS")
    if "NÃO TESTADO" in (antes["resultado"], depois["resultado"]):
        print("SEM COMPARAÇÃO: uma das versões não foi testada")
        return "sem comparação", 2
    a, d = entenderam(antes), entenderam(depois)
    n = len(antes["leituras"])
    fim = "melhorou" if d > a else "piorou" if d < a else "igual"
    for x, y in zip(antes["leituras"], depois["leituras"]):
        print(f"  {x['leitor']}\n    antes  ({'entendeu' if x['entendeu'] else 'não entendeu'}): {x['do_que_e']}\n    depois ({'entendeu' if y['entendeu'] else 'não entendeu'}): {y['do_que_e']}")
    print(f"{fim.upper()}: antes {a} de {n}, depois {d} de {n}")
    return fim, SAIDA[depois["resultado"]]


def salvar(pasta, nome, r):
    if pasta:
        gravar(Path(pasta) / f"{nome}.json", r)
        print(f"guardei em {Path(pasta) / nome}.json")
