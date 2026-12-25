# Prueba de los 3 Segundos: ¿alguien que no te conoce entiende tu pieza?

[![Prueba de los 3 Segundos](guia/assets/banner-es.jpg)](https://inematds.github.io/teste-3-segundos/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 Guía de uso **https://inematds.github.io/teste-3-segundos/guia/es/** · 🛠️ [Construir desde cero (PLAYBOOK)](PLAYBOOK.es.md)

## Qué es

Antes de publicar, puedes saber si alguien que nunca ha oído hablar de ti entiende tu pieza en 3 segundos. Sirve para videos, portadas, anuncios,
volantes, la parte superior de una página y textos. En una conversación nueva, la IA hace de alguien que no te conoce. Solo ve lo que cabe en 3 segundos y dice de qué trata, a quién se dirige, qué obtiene esa persona y qué causa confusión. Después, en otra conversación, se compara esa lectura con lo que querías decir. Es para quienes dan a conocer su propio trabajo. Necesitas Python, FFmpeg y una suscripción a Codex o Claude Code (IA que trabajan en tu computadora).

## Empieza por pedirle a la IA

```
Lee el repositorio https://github.com/inematds/teste-3-segundos (el README y la skill en skill/teste-3-segundos/SKILL.md).
Explícame en palabras sencillas qué hace y qué no promete. No instales ni cambies nada hasta que te dé el visto bueno.
Cuando te dé el visto bueno, descarga el kit, ejecuta python3 -m kit pronto y pídeme mi pieza y la frase que expresa lo que la persona debería entender.
Las respuestas del kit están en portugués. Tradúcelas al español para mí.
Muéstrame qué entendió la persona que no me conoce, qué la confundió y qué se perdió. No cambies mi frase para que pase la prueba. No publiques nada.
```

## Lo que no prometemos

- Que la pieza vaya a generar ventas o volverse viral. La prueba solo indica si se entiende.
- Que la IA sustituya a una persona. Tiene más paciencia que la gente y lee la letra pequeña incluso con la imagen reducida. «NÃO PASSOU» (NO PASÓ) pesa más que «PASSOU» (PASÓ).

## Cuánto cuesta

La guía y el kit son gratuitos. Para probar, necesitas la suscripción de Codex o de Claude Code; basta con una. El kit no usa clave de API ni cobra por prueba: cada prueba gasta el límite de tu plan. El precio de la suscripción, revísalo en el sitio oficial.

- **🧠 IA:** Hace el papel del desconocido y compara con lo que querías decir. En general son 2 preguntas por pieza con una IA, o 4 con las dos. Gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Separa los cuadros del video, reduce la imagen, recorta la parte superior de la página o la primera frase y cuenta el antes y el después. No gasta IA.

## Qué incluye el kit

Este kit te ayuda a descubrir, antes de publicar, si alguien que nunca ha oído hablar de ti entiende tu pieza en 3 segundos. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Recorte de 3 segundos](kit/olhar.py)**: separa lo que cabe en 3 segundos: 4 cuadros del video, la imagen reducida, la parte superior de la página o la primera frase.
- **[Prueba del desconocido](kit/teste.py)**: le muestra la pieza a una IA en una conversación nueva, que dice de qué se trata, a quién va dirigida, qué se gana y qué resulta confuso.
- **[Comparación con tu frase](kit/teste.py)**: compara lo que entendió quien vio la pieza por primera vez con lo que quisiste decir y muestra qué quedó claro, qué se perdió y si pasó la prueba.
- **[Antes y después](kit/teste.py)**: prueba dos versiones de la misma pieza y dice si la nueva mejoró, empeoró o quedó igual.
- **[Prueba a mano](kit/__main__.py)**: guarda lo que ve quien no conoce la pieza y la pregunta lista, para que la pegues en una conversación nueva.
- **[Revisión de la computadora](kit/pronto.py)**: revisa si Python y FFmpeg están instalados y si tu IA responde, y te avisa qué falta.

**Qué más incluye**

- **[Instrucciones para tu IA (en portugués)](skill/teste-3-segundos/SKILL.md)**: le enseña a Codex o a Claude Code a pedirte tu frase, hacer la prueba, explicar el resultado y sugerir un arreglo.
- **[Playbook](PLAYBOOK.es.md)**: muestra cómo armar el kit desde cero, con pedidos listos para la IA y una revisión en cada paso.
- **[Ejemplo con 14 piezas reales](exemplo)**: trae páginas, imágenes y frases de INEMA, con las respuestas de dos rondas, incluso las que no pasaron la prueba.
- **[Pruebas del programa](tests/test_kit.py)**: revisa si el kit funciona en tu computadora, con piezas de mentira y sin gastar tu suscripción.

---

## Instalación técnica

**Necesitas** Python 3.10+, FFmpeg (con `ffprobe`, salvo para la prueba de texto) y `codex` o `claude` en la terminal, con la sesión de tu suscripción ya iniciada (la aplicación por sí sola no basta). El kit solo usa la biblioteca estándar. Se probó en Linux con Python 3.12 el 23/12/2026. Las salidas del kit están en portugués.

```bash
git clone https://github.com/inematds/teste-3-segundos && cd teste-3-segundos
python3 -m unittest        # 20 pruebas con piezas sintéticas. La IA se simula y no consume cuota
python3 -m kit pronto      # verifica Python, FFmpeg y si tu IA responde (1 pregunta corta para cada una)
```

Ejecuta los comandos desde la raíz del repositorio. Para usar la skill en Claude Code, copia `skill/teste-3-segundos/` a `.claude/skills/` en el proyecto.
Para Codex, cópiala a `~/.agents/skills/`.

## El proceso, de principio a fin

🧠 tú · ⚙️ programa · 🤖 Codex o Claude Code

| # | paso | comando | quién |
|---|---|---|---|
| 1 | Verificar el equipo | `python3 -m kit pronto` | ⚙️ |
| 2 | Escribir en una frase lo que la persona debería entender | | 🧠 |
| 3 | Probar la pieza | `python3 -m kit testar folheto.jpg --quis-dizer "Un pastel de zanahoria con entrega a domicilio"` | ⚙️🤖 |
| 4 | Leer qué se entendió, qué se perdió y qué causó confusión. Cambiar una cosa | | 🧠 |
| 5 | Comparar las versiones | `python3 -m kit comparar antes.jpg depois.jpg --quis-dizer "Un pastel de zanahoria con entrega a domicilio"` | ⚙️🤖 |

| pieza | cómo probarla | qué ve la persona que no te conoce |
|---|---|---|
| video | `python3 -m kit testar video.mp4 --quis-dizer "…"` | 4 fotogramas de los primeros 3 segundos, sin sonido |
| portada, anuncio, volante | `python3 -m kit testar capa.png --quis-dizer "…"` | la imagen con hasta 640 px en el lado más largo |
| parte superior de una página | `python3 -m kit testar print.png --tipo pagina --quis-dizer "…"` (captura del celular con `--tipo celular`) | solo lo que aparece antes de desplazarte |
| texto | `python3 -m kit testar --texto "Pastel en tu puerta" --quis-dizer "…"` | la 1.ª frase, hasta 12 palabras |

La opción `--guardar <carpeta>` guarda el resultado en JSON. Con `--leitor codex` o `--leitor claude` participa una sola IA como lectora.
`python3 -m kit comparar "frase anterior" "frase nueva" --texto --quis-dizer "…"` compara dos textos.
`python3 -m kit preparar capa.png trabalho/capa` guarda la imagen y la pregunta para que las pegues en una conversación nueva, sin llamar a la IA.

Los códigos de salida son `0` para PASSOU (PASÓ) · `1` para NÃO PASSOU (NO PASÓ) · `2` si la IA no respondió (no cuenta como aprobación). En `comparar` se usa el resultado de la versión nueva.

**Cómo se mantiene la perspectiva de alguien que no te conoce**

- La IA que lee la pieza no recibe la frase que querías comunicar ni el nombre del archivo.
- Se ejecuta en una carpeta vacía, sin tus instrucciones personales (`CLAUDE.md`, `AGENTS.md`). En Codex, se usa una carpeta de configuración temporal con un enlace a tu sesión. Si los datos de inicio de sesión no están en el archivo `auth.json`, el kit usa la configuración habitual.
- Cuando usas las dos IA, una lee y la otra compara. La pieza solo pasa si todas la entendieron.

**Uso con suscripción.** El kit elimina las claves de API del entorno antes de llamar a `codex` y `claude`. Hace 2 llamadas por pieza con una IA y 4 con dos. **Para cambiar el modelo**, usa `TESTE3S_CODEX_MODELO` y `TESTE3S_CLAUDE_MODELO`. Si no las defines, se usa el modelo predeterminado del programa.

## El ejemplo (medido el 23/12/2026)

Se probaron 14 piezas de INEMA. La lista y las frases se guardaron en git antes de ejecutar la prueba ([amostra.py](exemplo/amostra.py)). Hicimos dos rondas
([1.ª](exemplo/resultados/), [2.ª](exemplo/resultados-2/)). Cada pieza obtuvo el mismo resultado en ambas rondas, aunque una de las 28 lecturas cambió.

| pieza | antes | después |
|---|---|---|
| página «Fora do volante» (Sin estar al volante) → «A IA trabalha sozinha e não estraga o que não tem volta» (La IA trabaja sola y no causa daños irreversibles) | 0 de 2 | 2 de 2 |
| página Dez Dimensões, rediseñada | 0 de 2 | 2 de 2 |
| frase «IA com prova» (IA con pruebas) → «Seu agente só vai dizer pronto depois de provar» (Tu agente solo dirá que está listo después de demostrarlo) | 0 de 2 | 2 de 2 |
| página Apps do Claude, con un titular más corto | 2 de 2 | 2 de 2 |
| página de inemaccbot, rediseñada | 0 de 2 | 0 de 2 (1 de 2 en la 2.ª ronda) |

Entre los banners, Confere Link, Espera sem Você y Cabe no Orçamento pasaron. **El de Carrossel Z no pasó** (0 de 2) porque el nombre no dice de qué trata.

**Límites de la medición.** La frase que expresa lo que queríamos decir es la actual, así que la versión anterior parte en desventaja. En Dez Dimensões también cambió la propuesta de la página.
La muestra es pequeña y solo incluye material nuestro. Para repetir la prueba, ejecuta `python3 -m exemplo.amostra trabalho/amostra` (56 llamadas).

## Kits que se complementan

La prueba nació en [Estilo Viral](https://github.com/inematds/estilo-viral) para evaluar el inicio del video. Ese kit aprende el estilo que admiras y arma el video completo.

Gratis en [INEMA.CLUB](https://inema.club). Licencia MIT.
