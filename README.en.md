# The 3-Second Test: Can a stranger understand your piece?

[![The 3-Second Test](guia/assets/banner-en.jpg)](https://inematds.github.io/teste-3-segundos/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 User guide **https://inematds.github.io/teste-3-segundos/guia/en/** · 🛠️ [Build from scratch (PLAYBOOK)](PLAYBOOK.en.md)

## What it is

Before you publish, find out whether someone who has never heard of you can understand your piece in 3 seconds. It works with videos, covers, ads, flyers, the top of a page, and text. In a fresh conversation, the AI plays the role of a stranger. It looks only at what fits into 3 seconds and tells you what the piece is about, who it’s for, what they stand to gain, and what’s confusing. Only then does a separate conversation compare that reading with what you meant. The test is for anyone who promotes their own work. It requires Python, FFmpeg, and a subscription to Codex or Claude Code (AI tools that work on your computer).

## Start by asking the AI

```
Read the repository at https://github.com/inematds/teste-3-segundos (the README and the skill at skill/teste-3-segundos/SKILL.md).
Explain in plain language what it does and what it doesn’t promise. Wait for my approval before installing or changing anything.
Once I approve, download the kit, run python3 -m kit pronto, and ask me for my piece and a sentence describing what someone should understand.
Show me what the stranger understood, what was confusing, and what got lost. Don’t change my sentence to make the test pass. Don’t publish anything.
The kit’s responses are in Portuguese. Translate them for me.
```

## What we don’t promise

- That your piece will sell or go viral. The test only tells you whether it’s understandable.
- That AI can replace a person. It has more patience than people and can read small print even when the image is scaled down. A `NÃO PASSOU` (FAIL) carries more weight than a `PASSOU` (PASS).

## How much it costs

The guide and the kit are free. To run a test, you need a Codex or Claude Code subscription; you only need one. The kit doesn’t use an API key or charge per test: each test uses part of your plan’s limit. For the subscription price, check the official website.

- **🧠 AI:** Plays the stranger and compares what it understood with what you meant. It usually takes 2 questions per piece of content with one AI, or 4 with both. Uses your plan’s limit.
- **⚙️ Software, no AI:** Splits the video into frames, shrinks the image, crops the top of the page or the first sentence, and tallies the before and after. Doesn’t use AI.

## What’s in the kit

This kit helps you find out, before you publish, if someone who's never heard of you can understand your content in 3 seconds. Here’s what you get:

**The main pieces**

- **[3-second cut](kit/olhar.py)**: keeps only what fits in 3 seconds: 4 frames from the video, the scaled-down image, the top of the page, or the first sentence.
- **[Stranger test](kit/teste.py)**: shows the piece to an AI in a fresh chat, which says what it's about, who it's for, what they get, and what's confusing.
- **[Comparison with your sentence](kit/teste.py)**: compares what the stranger understood with what you meant and shows what came through, what got lost, and whether it passed.
- **[Before and after](kit/teste.py)**: tests two versions of the same piece and tells you if the new one got better, got worse, or stayed the same.
- **[Manual test](kit/__main__.py)**: saves what the stranger sees and the ready-made question, so you can paste them into a fresh chat.
- **[Computer check](kit/pronto.py)**: checks whether Python and FFmpeg are installed and whether your AI responds, and tells you what's missing.

**What's included**

- **[Instructions for your AI (in Portuguese)](skill/teste-3-segundos/SKILL.md)**: teaches Codex or Claude Code to ask for your sentence, run the test, explain the result, and suggest a fix.
- **[Playbook](PLAYBOOK.en.md)**: shows how to build the kit from scratch, with ready-made prompts for the AI and a check at every step.
- **[Example with 14 real pieces](exemplo)**: includes INEMA pages, images, and sentences, with the answers from two rounds, including the ones that failed.
- **[Program tests](tests/test_kit.py)**: checks whether the kit works on your computer, using dummy pieces and without using up your subscription.

---

## Technical setup

**Requirements** include Python 3.10+, FFmpeg (with `ffprobe`, which you can skip if you’re only testing text), and either the `codex` or `claude` terminal CLI, already signed in with your subscription. The desktop app alone is insufficient. The kit uses only the standard library. Tested on Linux with Python 3.12 on December 23, 2026. The kit’s output is in Portuguese.

```bash
git clone https://github.com/inematds/teste-3-segundos && cd teste-3-segundos
python3 -m unittest        # 20 tests with synthetic samples. The AI is mocked, so the tests use no quota.
python3 -m kit pronto      # Checks Python, FFmpeg, and whether your AI tools respond (1 short question each).
```

Run the commands from the repository root. For Claude Code, copy `skill/teste-3-segundos/` to the project’s `.claude/skills/` directory.
For Codex, copy it to `~/.agents/skills/`.

## The process from start to finish

🧠 you · ⚙️ program · 🤖 Codex or Claude Code

| # | step | command | who |
|---|---|---|---|
| 1 | Check your setup | `python3 -m kit pronto` | ⚙️ |
| 2 | Write one sentence describing what someone should understand | | 🧠 |
| 3 | Test the piece | `python3 -m kit testar folheto.jpg --quis-dizer "A carrot cake delivered to your door"` | ⚙️🤖 |
| 4 | Read what came through, what got lost, and what was confusing. Change one thing. | | 🧠 |
| 5 | Compare the versions | `python3 -m kit comparar antes.jpg depois.jpg --quis-dizer "A carrot cake delivered to your door"` | ⚙️🤖 |

| piece | how to test it | what the stranger sees |
|---|---|---|
| video | `python3 -m kit testar video.mp4 --quis-dizer "…"` | 4 frames from the first 3 seconds, without sound |
| cover, ad, flyer | `python3 -m kit testar capa.png --quis-dizer "…"` | the image at up to 640 px on its longest side |
| top of a page | `python3 -m kit testar print.png --tipo pagina --quis-dizer "…"` (phone screenshot: `--tipo celular`) | only what’s visible before scrolling |
| text | `python3 -m kit testar --texto "Cake at your doorstep" --quis-dizer "…"` | the first sentence, up to 12 words |

Use `--guardar <folder>` to save the result as JSON. Use `--leitor codex` or `--leitor claude` for a single stranger.
`python3 -m kit comparar "old sentence" "new sentence" --texto --quis-dizer "…"` compares two pieces of text.
`python3 -m kit preparar capa.png trabalho/capa` saves the image and the question for you to paste into a fresh conversation without calling the AI.

Exit codes are `0` for `PASSOU` (PASS), `1` for `NÃO PASSOU` (FAIL), and `2` when the AI gives no response, which does not count as a pass. For `comparar`, the exit code reflects the result for the new version.

**How the stranger stays a stranger**

- The stranger sees neither the sentence describing what you meant nor the filename.
- The AI runs in an empty folder without your personal instructions (`CLAUDE.md`, `AGENTS.md`). For Codex, the kit uses a temporary configuration folder with a link to your sign-in details. If the sign-in details are absent from `auth.json`, the kit uses the regular configuration.
- With both AI tools, one reads and the other compares. The piece passes only if every reader understood it.

**Subscription only.** The kit removes API keys from the environment before calling `codex` and `claude`. It makes 2 calls per piece with one AI tool and 4 with two. **To change the model,** use `TESTE3S_CODEX_MODELO` and `TESTE3S_CLAUDE_MODELO`. If those variables are unset, each CLI uses its default model.

## The example (measured on December 23, 2026)

We tested 14 INEMA pieces. We committed the list and the sentences to git before running the test ([amostra.py](exemplo/amostra.py)). We ran it twice ([1st run](exemplo/resultados/), [2nd run](exemplo/resultados-2/)). Each piece had the same overall result in both runs. One of the 28 readings changed.

| piece | before | after |
|---|---|---|
| page “Fora do volante” (Hands off the wheel) → “A IA trabalha sozinha e não estraga o que não tem volta” (AI works on its own without breaking anything that can’t be undone) | 0 of 2 | 2 of 2 |
| Dez Dimensões page, reworked | 0 of 2 | 2 of 2 |
| sentence “IA com prova” (AI with proof) → “Seu agente só vai dizer pronto depois de provar” (Your agent will only say it’s done after proving it) | 0 of 2 | 2 of 2 |
| Apps do Claude page, with a shorter headline | 2 of 2 | 2 of 2 |
| inemaccbot page, reworked | 0 of 2 | 0 of 2 (1 of 2 in the 2nd run) |

The Confere Link, Espera sem Você, and Cabe no Orçamento banners passed. **The Carrossel Z banner failed** (0 of 2) because the name doesn’t explain what it is.

**Measurement limits.** We used the sentence that describes what we mean today, which puts the “before” version at a disadvantage. For Dez Dimensões, the page’s premise changed as well. The sample is small and contains only our own material. To repeat the test, run `python3 -m exemplo.amostra trabalho/amostra` (56 calls).

## Kits that work well together

The test started in [Estilo Viral](https://github.com/inematds/estilo-viral) as a way to check a video’s opening. Estilo Viral learns the style you admire and puts together the entire video.

Free on [INEMA.CLUB](https://inema.club). MIT License.
