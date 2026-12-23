---
name: teste-3-segundos
description: Testa se um estranho entende uma peça em 3 segundos (vídeo, capa, anúncio, folheto, topo de página ou primeira frase) e compara antes × depois. Use quando a pessoa disser "dá para entender?", "testa a minha capa", "meu anúncio está claro?", "testa o topo do meu site", "qual das duas versões se entende melhor". Serve para Codex e Claude Code.
---

# Teste dos 3 segundos

O kit fica na raiz deste repositório: `python3 -m kit --help`. Guarde tudo em `trabalho/`.

1. **Confira a máquina:** `python3 -m kit pronto`. Faltou algo, explique em uma frase e instale só com o sim da pessoa.
2. **Peça a frase ANTES de testar:** "o que a pessoa deveria entender, em uma frase?". Se ela não conseguir dizer, ajude com perguntas; esse é o primeiro
   defeito a resolver. Peça também a peça. De página, o print do topo: `--tipo pagina` (computador) ou `--tipo celular`.
3. **Teste:** `python3 -m kit testar <arquivo> --quis-dizer "<frase>" --guardar trabalho/<nome>`. Para uma frase: `--texto "<frase da peça>"`.
4. **Conte em linguagem simples:** o que o estranho entendeu, o que se perdeu e o que confundiu. Mesmo quando passou, mostre o que confundiu.
5. **Não passou:** sugira UM conserto, a partir do que faltou. O mais comum é trocar a metáfora pela coisa: quem faz, o que faz, para quem.
   A pessoa escolhe. Depois: `python3 -m kit comparar <antes> <depois> --quis-dizer "<a mesma frase>"`.

## Limites
- Nunca responda você mesmo no lugar do estranho: esta conversa já conhece a peça.
- Nunca mude a frase do que a pessoa quis dizer para o teste passar.
- `NÃO TESTADO` não é aprovação.
- Entender não é vender nem viralizar. A IA simula um estranho: em peça importante, recomende mostrar também a uma pessoa.
- Não publique nada.
