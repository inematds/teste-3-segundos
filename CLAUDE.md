# teste-3-segundos
Kit que mostra uma peça a um "estranho" (IA em conversa nova) e diz se ele entendeu em 3 segundos. Comece por `skill/teste-3-segundos/SKILL.md`.
- Testes: `python3 -m unittest` (não gastam cota; a IA é simulada).
- Só biblioteca padrão do Python + ffmpeg.
- Codex e Claude Code pela assinatura; o kit tira as chaves de API do ambiente antes de chamar.
- O estranho nunca recebe a frase do `--quis-dizer`, o nome do arquivo nem instruções pessoais. Há teste para os três.
- Não mudar pergunta nem critério para uma peça passar: resultado ruim se conta como saiu.
