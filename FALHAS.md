# Falhas

| data | o que quebrou | menor correção | tipo |
|---|---|---|---|
| 2026-12-23 | O Codex carrega o AGENTS.md pessoal mesmo com `--ignore-user-config`: o "estranho" já conhecia o dono | pasta de configuração temporária só com atalho para o login; teste próprio | infra |
| 2026-12-23 | A IA devolveu JSON malformado e a comparação saiu NÃO TESTADO | uma conversa nova, com a mesma pergunta; na 2ª falha continua NÃO TESTADO; teste próprio | infra |
