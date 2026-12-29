---
name: explainer-video
description: Crea videos explicativos (9:16, 16:9, 1:1 o 4:5) con perfil guardado, guión natural, storyboard previo en 5 campos, diccionario SAY para TTS, subtítulos sincronizados y entrega exclusiva en MP4 dentro de exportados/.
---

# Explainer Video (solo MP4)

Este skill aplica las técnicas narrativas y de control de calidad de `explainer` dentro de `estudio reels`. El único entregable final es un archivo `.mp4` en `exportados/`. Si HyperFrames usa una composición HTML durante el render, vive dentro de una carpeta temporal (`trabajo_<nombre>/`) y se elimina al aprobar el control de calidad.

## Paso 0: revisar `perfil.md` y la fuente
1. Leé `perfil.md` en la raíz del proyecto.
2. Resumilo en una línea (formato, voz, estilo, duración, subtítulos, idioma) y preguntá si se usa ese perfil.
3. Si el usuario pide cambios puntuales, aplicalos solo a ese video o actualizá `perfil.md` si pide guardarlos.
4. Si el material fuente es un `.html` narrado con blobs Base64 (`data:audio/...` o `data:image/...`), limpiá primero el archivo con `.\.venv\Scripts\python.exe scripts\utilidades_video.py limpiar-html --input "<archivo.html>" --output "<trabajo>\fuente_texto.txt"` antes de leerlo.
5. Si el video lleva logos o paleta institucional, seguí también `.agents/skills/identidad-institucional/SKILL.md`. Si dura entre `120 s` y `300 s` o muestra código, seguí `.agents/skills/tutorial-largo-codigo/SKILL.md`.

## Paso 1: guión y storyboard (esperar OK)
Antes de sintetizar audio o renderizar, presentá en el chat:
1. **Guión por bloques** calculado a unas `2,5` palabras por segundo:
   - `30–45 s`: 5 a 6 bloques (`80–110` palabras).
   - `45–65 s`: 6 a 8 bloques (`110–160` palabras).
   - `60–90 s`: 7 a 9 bloques (`160–220` palabras).
   - Confirmá el tono según el objetivo: si el video *enseña a hacer algo*, redactalo en segunda persona (voseo rioplatense) con pasos accionables; si solo resume o informa, usá tono explicativo directo.
   - Primera frase con gancho concreto (un dato, una paradoja o una pregunta directa).
   - Una idea por bloque y analogías visuales para conceptos abstractos.
   - Sin fórmulas gastadas ("no es X, es Y"), sin cierres vacíos y sin relleno.
2. **Storyboard de una línea por escena** con 5 campos:
   - **Héroe:** único movimiento o foco principal.
   - **Palabra clave:** término de la voz que dispara la entrada.
   - **Escala:** qué magnitud se compara con otra.
   - **Continuidad:** qué elemento sigue desde la escena anterior.
   - **Imagen final:** estado quieto y legible al cerrar la escena.
3. Esperá el OK del usuario. Si escribió "hacelo directo", salteá esta pausa y seguí al Paso 2.

## Regla híbrida de pantalla
- **Explainers narrados:** máximo 4 palabras en pantalla por escena (sin contar subtítulos). La pantalla acompaña la voz mediante íconos, formas o acciones animadas; los subtítulos llevan el texto.
- **Balances, placas y datos institucionales:** cuando el video adapta carruseles, tableros o cifras, se permiten números, etiquetas breves y ejes necesarios, manteniendo un solo foco por plano.
- **Sin emojis Unicode** dentro de las composiciones animadas.

## Paso 2: producción y entrega en MP4
1. **Diccionario `SAY`:** prepará una versión hablada del guión antes de llamar a Edge TTS para que números, fechas y siglas suenen naturales (ej. `2026` como `dos mil veintiséis`, `RAG` como `erre a ge`, `FV` como `Frente Verde`).
2. **Locución primero:** generá `trabajo_<nombre>/voz.mp3` con `.\.venv\Scripts\edge-tts.exe --voice es-AR-ElenaNeural` y medí su duración real con `ffprobe` antes de fijar la duración del video.
3. **Subtítulos:** corré `.\.venv\Scripts\whisper.exe` (`--model base --language es --output_format srt --fp16 False`). Revisá y corregí nombres propios, siglas y años manteniendo las marcas de tiempo reales. Después corré `.\.venv\Scripts\python.exe scripts\utilidades_video.py validar-srt --input trabajo_<nombre>\voz.srt --output trabajo_<nombre>\voz_limpio.srt --max-dur <segundos>` para asegurar timestamps `HH:MM:SS,mmm` y descartar alucinaciones al final del clip.
   - Por defecto: frases simples de 2 a 4 palabras en el tercio inferior.
   - Si el perfil o el pedido solicita karaoke: resaltar la palabra activa según los tiempos por palabra.
4. **Gancho y composición temporal:** el cuadro `0` tiene que verse terminado y legible como miniatura. Anclá cada cambio de escena a las marcas reales del audio. Si rotás grupos `<g>` dentro de un `<svg>` con GSAP, usá `svgOrigin: "cx cy"` (no `transform-origin` en CSS).
5. **Render con HyperFrames:** usá `.\node_modules\.bin\hyperframes.cmd render -c ".\trabajo_<nombre>\escena.html" -o ".\trabajo_<nombre>\raw.mp4" --low-memory-mode --fps 30`.
6. **Ensamblaje con FFmpeg:** uní `raw.mp4` + `voz.mp3` y quemá el `.srt` con ruta relativa `/`, `:charenc=UTF-8`, `libx264`, `-pix_fmt yuv420p`, `aac`, `-movflags +faststart` y salida en `exportados/<nombre>.mp4`.
   - Recordatorio: en `force_style` de `libass`, los colores van en orden **BGR** (`&HAABBGGRR`), no RGB. Usá `scripts\utilidades_video.py hex-a-bgr` para calcularlos sin errores.
7. **QA obligatorio:** verificá metadata con `ffprobe` y extraé al menos 2 fotogramas PNG (incluyendo el arranque, un cruce de tarjetas si existe y una escena media o de cierre) para revisar márgenes, contraste, ausencia de solapamientos, tildes y color de caja de subtítulos.
8. **Limpieza:** una vez verificado el `.mp4` en `exportados/`, eliminá `trabajo_<nombre>/` (incluyendo el HTML y los archivos intermedios), salvo que el usuario pida conservarlos.
