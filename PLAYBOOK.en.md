# PLAYBOOK: From an empty folder to The 3-Second Test

🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)

## 1. What you’ll build

A program that shows your piece to a stranger and tells you whether they understood it. It runs on your computer when you call it.

```
your piece ──► only what fits in 3 s ──► STRANGER (new chat) ──► "it's about…, what's confusing is…"
                                                                  │
what you meant ──────────────────────────────────────► COMPARISON (another chat)
                                                                  │
                                          PASSOU / NÃO PASSOU ◄───┘
```

`PASSOU` (PASS) / `NÃO PASSOU` (FAIL)

The comparison is the only step that uses your statement of what you meant. The stranger never sees it.

## 2. Before you start

| what you need | how to check |
|---|---|
| Python 3.10+ | `python3 --version` |
| FFmpeg | `ffmpeg -version` and `ffprobe -version` |
| `codex` and/or `claude`, signed in with your subscription | `codex login status` · open `claude` |

The kit is free and uses no API. It asks 2 questions per piece with one AI and 4 with two, within your subscription limits.
The kit’s output is in Portuguese.
Tested on Linux on December 23, 2026.

## 3. The folders

```
kit/olhar.py       trims the piece to 4 frames, a resized image, the top of a page, or the 1st sentence
kit/teste.py       the stranger, the comparison, and the before-and-after check
kit/comum.py       starts a new chat through your subscription, with no API key or personal instructions
kit/pronto.py      checks your machine and which AIs respond
kit/__main__.py    the commands
skill/teste-3-segundos/SKILL.md   step-by-step instructions for Codex or Claude Code
exemplo/           14 INEMA pieces, with responses from both rounds
tests/test_kit.py  20 tests that use none of your quota
trabalho/          your tests (outside Git)
```

## 4. Steps

### Step 1: Download and test ⚙️
```bash
git clone https://github.com/inematds/teste-3-segundos && cd teste-3-segundos
python3 -m unittest
python3 -m kit pronto
```
Check that the last line of the tests is `OK` (all tests passed) and that the last line of the kit command starts with `PRONTO` (READY).

### Step 2: See what the stranger sees ⚙️
```bash
python3 -m kit preparar exemplo/pecas/imagem-carrossel-z.jpg trabalho/olhar
```
Check that `trabalho/olhar/olhar.jpg` and `trabalho/olhar/pergunta.txt` exist. This step calls no AI.

To build this part from scratch, use this prompt:
```
Write kit/olhar.py. It takes a piece and saves only what fits in 3 seconds: for video, 4 frames side by side (0.1 s, 1 s, 1.9 s, and
2.8 s); for an image, a copy with a maximum of 640 px on its longest side; for a page screenshot, the top before scrolling; for text,
the first sentence, up to 12 words. Use only the standard library and ffmpeg. Say when anything is cut.
```

### Step 3: The stranger and the comparison 🤖⚙️
Use this prompt to build it:
```
Write kit/teste.py with two separate prompts. Send the first to a new chat in an empty folder, without my personal instructions or my
statement of what I meant. Ask what the piece is about, who it’s for, what I get out of it, and what’s confusing. The second prompt goes
to another chat, gets the statement and the response, and determines whether the person understood. Getting only the general topic right
counts as a fail. An AI that gave no response never counts as a pass.
```
Both prompts are at the top of `kit/teste.py` (`LEITOR` and `JUIZ`).
```bash
python3 -m kit testar --texto "IA com prova" --quis-dizer "O seu agente de IA só vai dizer que terminou depois de provar que terminou."
```
This tests “IA com prova” (AI with proof) against the intended message “O seu agente de IA só vai dizer que terminou depois de provar que terminou.” (Your AI agent will only say it’s finished after proving it’s finished.)

We got `NÃO PASSOU` (FAIL) in both rounds. The AI may phrase its response differently.

### Step 4: Your piece 🧠
Write your statement first, then run the test. If you write it after seeing the response, the test loses its purpose.
```bash
python3 -m kit testar minha-capa.png --quis-dizer "A carrot cake delivered to your door" --guardar trabalho/capa
```
Check that the output includes `PASSOU` (PASS) or `NÃO PASSOU` (FAIL) and that `trabalho/capa/minha-capa.json` exists.

### Step 5: Fix and compare 🧠🤖
Change one thing based on “Faltou” (What was missing). Then run:
```bash
python3 -m kit comparar capa-antes.png capa-depois.png --quis-dizer "A carrot cake delivered to your door" --guardar trabalho/capa
```
Check that the last line before “guardei” (saved) shows `MELHOROU` (IMPROVED), `IGUAL` (UNCHANGED), or `PIOROU` (GOT WORSE), along with the count.

## 5. Scheduling and monitoring

You run the kit whenever you have a piece to test. The JSON files you save are your test history.

## 6. When things go wrong

| what happened to us | what to do |
|---|---|
| Codex loaded the owner’s personal instructions, so the “stranger” already knew the project | The kit now opens a chat without those instructions. If you build your own, ask the AI which instructions it received. |
| The AI read the small print even after the image was resized | Read the answer about what was confusing. If the piece is important, show it to a person. |
| The redesigned page still failed | Read what was missing. Our page named several systems and left out that they produce videos. |
| `NÃO TESTADO` (NOT TESTED) | The AI gave no response (sign-in or usage limit). Run it again or use `--leitor` with the other AI. |

## 7. Next steps

- Change the first line of the stranger’s prompt to simulate your audience (“you’re a grandmother who uses her phone to talk to her family”).
- Test your email subject line and product name with `--texto`.
- To put together the whole video, see [Estilo Viral](https://github.com/inematds/estilo-viral).
