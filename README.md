# Teste dos 3 Segundos: um estranho entende a sua peça?

[![Teste dos 3 Segundos](guia/assets/banner.jpg)](https://inematds.github.io/teste-3-segundos/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 Guia de uso: **https://inematds.github.io/teste-3-segundos/guia/** · 🛠️ [Construir do zero (PLAYBOOK)](PLAYBOOK.md)

## O que é

Antes de publicar, você descobre se quem nunca ouviu falar de você entende a sua peça em 3 segundos. Serve para vídeo, capa, anúncio,
folheto, topo de página e texto. A IA faz o papel de um estranho, em uma conversa nova: olha só o que cabe em 3 segundos e diz do que é, para
quem é, o que ganha e o que confunde. Só depois outra conversa compara isso com o que você quis dizer. É para quem divulga o próprio
trabalho. Precisa de Python, FFmpeg e da assinatura do Codex ou do Claude Code (IAs que trabalham dentro do seu computador).

## Comece pedindo à IA

```
Leia o repositório https://github.com/inematds/teste-3-segundos (o README e a skill em skill/teste-3-segundos/SKILL.md).
Me explique em linguagem simples o que ele faz e o que ele não promete. Não instale nem mude nada antes do meu sim.
Com o meu sim: baixe o kit, rode python3 -m kit pronto e peça a minha peça e a frase do que a pessoa deveria entender.
Mostre o que o estranho entendeu, o que confundiu e o que se perdeu. Não mude a minha frase para o teste passar. Não publique nada.
```

## O que não prometemos

- Que a peça vai vender ou viralizar. O teste só diz se dá para entender.
- Que a IA substitui uma pessoa. Ela tem mais paciência que gente e lê letra pequena, mesmo com a imagem reduzida. "Não passou" pesa mais que "passou".

## Quanto custa

O guia e o kit são gratuitos. Para testar, você precisa da assinatura do Codex ou do Claude Code; basta uma. O kit não usa chave de API nem cobra por teste: cada teste gasta o limite do seu plano. O preço da assinatura, confira no site oficial.

- **🧠 IA:** Faz o papel do estranho e compara com o que você quis dizer. Em geral são 2 perguntas por peça com uma IA, ou 4 com as duas. Gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Separa os quadros do vídeo, reduz a imagem, recorta o topo da página ou a primeira frase e conta o antes e depois. Não gasta IA.

## O que vem no kit

Este kit serve para você descobrir, antes de publicar, se quem nunca ouviu falar de você entende a sua peça em 3 segundos. Para isso, você recebe:

**As peças principais**

- **[Recorte de 3 segundos](kit/olhar.py)**: separa o que cabe em 3 segundos: 4 quadros do vídeo, a imagem reduzida, o topo da página ou a primeira frase.
- **[Teste do estranho](kit/teste.py)**: mostra a peça a uma IA em conversa nova, que diz do que é, para quem é, o que se ganha e o que confunde.
- **[Comparação com a sua frase](kit/teste.py)**: compara o que o estranho entendeu com o que você quis dizer e mostra o que chegou, o que faltou e se passou.
- **[Antes e depois](kit/teste.py)**: testa duas versões da mesma peça e diz se a nova melhorou, piorou ou ficou igual.
- **[Teste à mão](kit/__main__.py)**: grava o que o estranho vê e a pergunta pronta, para você colar numa conversa nova.
- **[Conferência do computador](kit/pronto.py)**: confere se o Python e o FFmpeg estão instalados e se a sua IA responde, e avisa o que falta.

**O que vem junto**

- **[Instruções para a sua IA](skill/teste-3-segundos/SKILL.md)**: ensina o Codex ou o Claude Code a pedir a sua frase, rodar o teste, explicar o resultado e sugerir um conserto.
- **[Playbook](PLAYBOOK.md)**: mostra como montar o kit do zero, com pedidos prontos para a IA e uma conferência em cada passo.
- **[Exemplo com 14 peças reais](exemplo)**: traz páginas, imagens e frases do INEMA, com as respostas de duas rodadas, inclusive as que não passaram.
- **[Testes do programa](tests/test_kit.py)**: confere se o kit funciona no seu computador, com peças de mentira e sem gastar a sua assinatura.

---

## Instalação técnica

**Precisa:** Python 3.10+, FFmpeg (com `ffprobe`; só o teste de texto dispensa) e o `codex` ou o `claude` de terminal, já com login da
assinatura (o aplicativo sozinho não basta). O kit usa só a biblioteca padrão. Testado em Linux, com Python 3.12, em 23/12/2026.

```bash
git clone https://github.com/inematds/teste-3-segundos && cd teste-3-segundos
python3 -m unittest        # 20 testes com peças sintéticas; a IA é simulada e não gasta cota
python3 -m kit pronto      # confere Python, FFmpeg e se a sua IA responde (1 pergunta curta a cada uma)
```

Rode os comandos a partir da raiz do repositório. Skill no Claude Code: copie `skill/teste-3-segundos/` para `.claude/skills/` do projeto.
No Codex: para `~/.agents/skills/`.

## O processo, do início ao fim

🧠 você · ⚙️ programa · 🤖 Codex ou Claude Code

| # | passo | comando | quem |
|---|---|---|---|
| 1 | Conferir a máquina | `python3 -m kit pronto` | ⚙️ |
| 2 | Escrever, em uma frase, o que a pessoa deveria entender | | 🧠 |
| 3 | Testar a peça | `python3 -m kit testar folheto.jpg --quis-dizer "Um bolo de cenoura entregue em casa"` | ⚙️🤖 |
| 4 | Ler o que chegou, o que se perdeu e o que confundiu; mudar uma coisa | | 🧠 |
| 5 | Comparar as versões | `python3 -m kit comparar antes.jpg depois.jpg --quis-dizer "Um bolo de cenoura entregue em casa"` | ⚙️🤖 |

| peça | como testar | o que o estranho vê |
|---|---|---|
| vídeo | `python3 -m kit testar video.mp4 --quis-dizer "…"` | 4 quadros dos 3 primeiros segundos, sem som |
| capa, anúncio, folheto | `python3 -m kit testar capa.png --quis-dizer "…"` | a imagem com até 640 px no lado maior |
| topo de página | `python3 -m kit testar print.png --tipo pagina --quis-dizer "…"` (print do celular: `--tipo celular`) | só o que aparece antes de rolar |
| texto | `python3 -m kit testar --texto "Bolo na sua porta" --quis-dizer "…"` | a 1ª frase, até 12 palavras |

Opções: `--guardar <pasta>` grava o resultado em JSON. `--leitor codex` ou `--leitor claude` usa um estranho só.
`python3 -m kit comparar "frase antiga" "frase nova" --texto --quis-dizer "…"` compara dois textos.
`python3 -m kit preparar capa.png trabalho/capa` não chama IA: grava a imagem e a pergunta para você colar em uma conversa nova.

Saídas: `0` passou · `1` não passou · `2` a IA não respondeu (não vale como aprovação). No `comparar`, vale o resultado da versão nova.

**Como o estranho continua estranho:**
- não recebe a frase do que você quis dizer, nem o nome do arquivo;
- roda em pasta vazia e sem as suas instruções pessoais (`CLAUDE.md`, `AGENTS.md`). No Codex, isso usa uma pasta de configuração
  temporária com um atalho para o seu login. Se o login não estiver no arquivo `auth.json`, o kit usa a configuração normal;
- com as duas IAs, uma lê e a outra compara. Só passa quando todas entenderam.

**Assinatura, não API:** o kit tira as chaves de API do ambiente antes de chamar o `codex` e o `claude`. São 2 chamadas por peça com uma IA e 4 com
duas. **Trocar o modelo:** `TESTE3S_CODEX_MODELO` e `TESTE3S_CLAUDE_MODELO`. Sem elas, vale o padrão do programa.

## O exemplo (medido em 23/12/2026)

14 peças do INEMA, com a lista e as frases gravadas no git antes de rodar ([amostra.py](exemplo/amostra.py)). Rodamos duas vezes
([1ª](exemplo/resultados/), [2ª](exemplo/resultados-2/)). O resultado de cada peça foi o mesmo nas duas; uma das 28 leituras mudou.

| peça | antes | depois |
|---|---|---|
| página "Fora do volante" → "A IA trabalha sozinha e não estraga o que não tem volta" | 0 de 2 | 2 de 2 |
| página Dez Dimensões, refeita | 0 de 2 | 2 de 2 |
| frase "IA com prova" → "Seu agente só vai dizer pronto depois de provar" | 0 de 2 | 2 de 2 |
| página Apps do Claude, manchete encurtada | 2 de 2 | 2 de 2 |
| página do inemaccbot, refeita | 0 de 2 | 0 de 2 (1 de 2 na 2ª rodada) |

Banners: Confere Link, Espera sem Você e Cabe no Orçamento passaram; **o do Carrossel Z não passou** (0 de 2): o nome não diz o que é.

**Limites da medida:** a frase do que queríamos dizer é a de hoje, então o "antes" larga em desvantagem; na Dez Dimensões a proposta da página mudou junto.
A amostra é pequena e só tem material nosso. Para refazer: `python3 -m exemplo.amostra trabalho/amostra` (56 chamadas).

## Kits que combinam

[Estilo Viral](https://github.com/inematds/estilo-viral): o teste nasceu lá, para a abertura do vídeo. Ele aprende o estilo que você admira e monta o vídeo inteiro.

Grátis no [INEMA.CLUB](https://inema.club). Licença MIT.
