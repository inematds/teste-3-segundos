# PLAYBOOK: de la carpeta vacía a la Prueba de los 3 Segundos

🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)

## 1. Lo que vas a construir

Un programa que le muestra tu pieza a una persona desconocida y te dice si la entendió. Se ejecuta en tu computadora cuando lo llamas.

```
tu pieza ──► solo lo que cabe en 3 s ──► PERSONA DESCONOCIDA (conversación nueva) ──► "trata de…, confunde…"
                                                                                           │
lo que quisiste decir ──────────────────────────────────────────────► COMPARACIÓN (otra conversación)
                                                                                           │
                         PASSOU (APROBÓ) / NÃO PASSOU (NO APROBÓ) ◄─────────────────────────┘
```

La frase que expresa lo que quisiste decir se usa únicamente en la comparación. La persona desconocida nunca la ve.

## 2. Antes de empezar

| qué | cómo verificarlo |
|---|---|
| Python 3.10+ | `python3 --version` |
| FFmpeg | `ffmpeg -version` y `ffprobe -version` |
| `codex` y/o `claude` con la sesión de tu suscripción iniciada | `codex login status` · abrir `claude` |

El kit es gratis y no usa ninguna API. Hace 2 preguntas por pieza con una IA y 4 con dos, dentro del límite de tu suscripción. Las salidas del kit están en portugués.  
Probado en Linux el 23/12/2026.

## 3. Las carpetas

```
kit/olhar.py       recorta la pieza: 4 fotogramas, imagen reducida, parte superior de la página, 1.ª frase
kit/teste.py       la persona desconocida, la comparación y el antes y el después
kit/comum.py       la conversación nueva mediante la suscripción, sin clave de API ni instrucciones personales
kit/pronto.py      verifica el equipo y qué IA responden
kit/__main__.py    los comandos
skill/teste-3-segundos/SKILL.md   el paso a paso para Codex o Claude Code
exemplo/           14 piezas de INEMA, con las respuestas de las dos rondas
tests/test_kit.py  20 pruebas que no consumen cuota
trabalho/          tus pruebas (fuera de git)
```

## 4. Pasos

### Paso 1: descargar y probar ⚙️
```bash
git clone https://github.com/inematds/teste-3-segundos && cd teste-3-segundos
python3 -m unittest
python3 -m kit pronto
```
La última línea de las pruebas es `OK` (correcto) y la última línea del segundo comando empieza con `PRONTO` (LISTO).

### Paso 2: ver lo que ve la persona desconocida ⚙️
```bash
python3 -m kit preparar exemplo/pecas/imagem-carrossel-z.jpg trabalho/olhar
```
Comprueba que existen `trabalho/olhar/olhar.jpg` y `trabalho/olhar/pergunta.txt`. Este paso se ejecuta sin consultar a ninguna IA.

Para construir esta parte desde cero, usa este pedido.

```
Escribe kit/olhar.py. Recibe una pieza y guarda solo lo que cabe en 3 segundos: del video, 4 fotogramas uno al lado del otro (0,1 s, 1 s, 1,9 s y
2,8 s); de la imagen, una copia de hasta 640 px en el lado más largo; de la captura de una página, la parte superior visible antes de desplazarse; del texto, la primera frase, hasta 12
palabras. Usa solo la biblioteca estándar y ffmpeg. Avisa cuando recortes algo.
```

### Paso 3: la persona desconocida y la comparación 🤖⚙️
Usa este pedido para construirlo.

```
Escribe kit/teste.py con dos preguntas separadas. La primera va a una conversación nueva, en una carpeta vacía, sin mis instrucciones personales
ni la frase que expresa lo que quise decir: de qué trata, para quién es, qué gano y qué confunde. La segunda, en otra conversación, recibe la frase y la
respuesta y dice si la persona entendió. Acertar solo el tema general cuenta como un no. Si una IA no responde, nunca se cuenta como aprobación.
```
Las dos preguntas, tal como aparecen en el kit, están al inicio de `kit/teste.py` (`LEITOR` y `JUIZ`).
```bash
python3 -m kit testar --texto "IA com prova" --quis-dizer "O seu agente de IA só vai dizer que terminou depois de provar que terminou."
```
El comando prueba la frase «IA com prova» (IA con pruebas) con esta intención: «O seu agente de IA só vai dizer que terminou depois de provar que terminou.» (Tu agente de IA solo dirá que terminó después de demostrarlo).

Obtuvimos `NÃO PASSOU` (NO APROBÓ) en las dos rondas. La IA puede responder con otras palabras.

### Paso 4: tu pieza 🧠
Escribe primero la frase y luego ejecuta el comando. Si escribes la frase después de ver la respuesta, la prueba pierde su sentido.
```bash
python3 -m kit testar minha-capa.png --quis-dizer "Un pastel de zanahoria entregado a domicilio" --guardar trabalho/capa
```
Aparece `PASSOU` (APROBÓ) o `NÃO PASSOU` (NO APROBÓ), y se genera el archivo `trabalho/capa/minha-capa.json`.

### Paso 5: corregir y comparar 🧠🤖
Cambia una cosa según lo que apareció en «Faltou» (Lo que faltó). Después, ejecuta el comando.

```bash
python3 -m kit comparar capa-antes.png capa-depois.png --quis-dizer "Un pastel de zanahoria entregado a domicilio" --guardar trabalho/capa
```
La última línea antes de «guardei» (guardé) dice `MELHOROU` (MEJORÓ), `IGUAL` (IGUAL) o `PIOROU` (EMPEORÓ), junto con el conteo.

## 5. Programación y monitoreo

Ejecuta el kit cuando tengas una pieza para probar. Los archivos JSON que guardaste forman el historial.

## 6. Cuando algo salga mal

| qué nos pasó | qué hacer |
|---|---|
| Codex cargaba las instrucciones personales del usuario y la persona desconocida ya conocía el proyecto | El kit ya abre una conversación sin esas instrucciones. Si escribes tu propio programa, pregúntale a la IA qué instrucciones recibió |
| Incluso con la imagen reducida, la IA leyó la letra pequeña | Es una limitación. Revisa qué causó confusión y, si la pieza es importante, muéstrasela a una persona |
| La página rediseñada siguió sin aprobar | Lee lo que faltó. La nuestra mencionaba muchos sistemas y omitía que allí se producen videos |
| `NÃO TESTADO` (NO PROBADO) | La IA no respondió (inicio de sesión o límite de uso). Vuelve a ejecutar el comando o usa `--leitor` con la otra IA |

## 7. Próximos pasos

- Cambia la primera línea de la pregunta para simular a alguien de tu público («eres una abuela que usa el celular para hablar con su familia»).
- Prueba el asunto del correo y el nombre del producto con `--texto`.
- Para armar el video completo, consulta [Estilo Viral](https://github.com/inematds/estilo-viral).
