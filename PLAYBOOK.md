# PLAYBOOK: da pasta vazia ao teste dos 3 segundos

🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)

## 1. O que você vai construir

Um programa que mostra a sua peça a um estranho e diz se ele entendeu. Ele roda no seu computador, quando você chama.

```
sua peça ──► só o que cabe em 3 s ──► ESTRANHO (conversa nova) ──► "é sobre…, confunde…"
                                                                          │
o que você quis dizer ────────────────────────────────────────► COMPARAÇÃO (outra conversa)
                                                                          │
                                                  PASSOU / NÃO PASSOU ◄───┘
```

A ideia central: a frase do que você quis dizer só entra na comparação. O estranho nunca a vê.

## 2. Antes de começar

| o quê | conferir |
|---|---|
| Python 3.10+ | `python3 --version` |
| FFmpeg | `ffmpeg -version` e `ffprobe -version` |
| `codex` e/ou `claude` com login da assinatura | `codex login status` · abrir o `claude` |

Custo: o kit é grátis e não usa API. São 2 perguntas por peça com uma IA e 4 com duas, dentro do limite da sua assinatura.
Testado em Linux em 23/12/2026.

## 3. As pastas

```
kit/olhar.py       corta a peça: 4 quadros, imagem reduzida, topo da página, 1ª frase
kit/teste.py       o estranho, a comparação e o antes × depois
kit/comum.py       a conversa nova pela assinatura, sem chave de API e sem instruções pessoais
kit/pronto.py      confere a máquina e quais IAs respondem
kit/__main__.py    os comandos
skill/teste-3-segundos/SKILL.md   o passo a passo para o Codex ou o Claude Code
exemplo/           14 peças do INEMA, com as respostas das duas rodadas
tests/test_kit.py  20 testes sem gastar cota
trabalho/          os seus testes (fora do git)
```

## 4. Passos

### Passo 1: baixar e testar ⚙️
```bash
git clone https://github.com/inematds/teste-3-segundos && cd teste-3-segundos
python3 -m unittest
python3 -m kit pronto
```
Conferência: a última linha dos testes é `OK`, e a última linha do `kit pronto` começa com `PRONTO`.

### Passo 2: ver o que o estranho vê ⚙️
```bash
python3 -m kit preparar exemplo/pecas/imagem-carrossel-z.jpg trabalho/olhar
```
Conferência: existem `trabalho/olhar/olhar.jpg` e `trabalho/olhar/pergunta.txt`. Nenhuma IA foi chamada.

Para construir esta parte do zero, use este pedido:
```
Escreva kit/olhar.py. Ele recebe uma peça e grava só o que cabe em 3 segundos: do vídeo, 4 quadros lado a lado (0,1 s, 1 s, 1,9 s e
2,8 s); da imagem, uma cópia com até 640 px no lado maior; do print de página, o topo antes de rolar; do texto, a primeira frase, até 12
palavras. Use só a biblioteca padrão e o ffmpeg. Avise quando cortar alguma coisa.
```

### Passo 3: o estranho e a comparação 🤖⚙️
Pedido para construir:
```
Escreva kit/teste.py com duas perguntas separadas. A primeira vai para uma conversa nova, em pasta vazia, sem as minhas instruções pessoais
e sem a frase do que eu quis dizer: do que é, para quem é, o que ganho, o que confunde. A segunda, em outra conversa, recebe a frase e a
resposta e diz se a pessoa entendeu. Acertar só o tema geral conta como não. IA que não respondeu nunca conta como aprovação.
```
As duas perguntas, como estão no kit, ficam no começo de `kit/teste.py` (`LEITOR` e `JUIZ`).
```bash
python3 -m kit testar --texto "IA com prova" --quis-dizer "O seu agente de IA só vai dizer que terminou depois de provar que terminou."
```
Conferência: `NÃO PASSOU`. Foi o nosso resultado nas duas rodadas. A resposta da IA pode variar nas palavras.

### Passo 4: a sua peça 🧠
Escreva primeiro a frase, depois rode. Se você escrever a frase olhando para a resposta, o teste perde o sentido.
```bash
python3 -m kit testar minha-capa.png --quis-dizer "Um bolo de cenoura entregue em casa" --guardar trabalho/capa
```
Conferência: aparece `PASSOU` ou `NÃO PASSOU`, e o arquivo `trabalho/capa/minha-capa.json`.

### Passo 5: consertar e comparar 🧠🤖
Mude uma coisa, a partir do que saiu em "Faltou". Depois:
```bash
python3 -m kit comparar capa-antes.png capa-depois.png --quis-dizer "Um bolo de cenoura entregue em casa" --guardar trabalho/capa
```
Conferência: a última linha antes de "guardei" diz `MELHOROU`, `IGUAL` ou `PIOROU`, com a contagem.

## 5. Agendamento e monitoramento

Não há nada agendado: você roda quando tem uma peça para testar. O histórico são os arquivos JSON que você guardou.

## 6. Quando der errado

| o que aconteceu com a gente | o que fazer |
|---|---|
| O Codex carregava as instruções pessoais do dono, e o "estranho" já conhecia o projeto | corrigido: o kit abre uma conversa sem elas. Se você escrever o seu, pergunte à IA que instruções ela recebeu |
| Mesmo com a imagem reduzida, a IA leu letra pequena | é um limite: leia "o que confunde" e, em peça importante, mostre a uma pessoa |
| A página refeita continuou reprovada | leia o que faltou. A nossa citava muitos sistemas e não dizia que dali saem vídeos |
| `NÃO TESTADO` | a IA não respondeu (login, limite de uso). Rode de novo ou use `--leitor` com a outra |

## 7. Próximos passos

- Troque a primeira linha da pergunta do estranho para simular o seu público ("você é uma avó que usa o celular para falar com a família").
- Teste o assunto do e-mail e o nome do produto com `--texto`.
- Para montar o vídeo inteiro, veja o [Estilo Viral](https://github.com/inematds/estilo-viral).
