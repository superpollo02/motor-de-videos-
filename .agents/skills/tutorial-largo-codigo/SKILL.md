---
name: tutorial-largo-codigo
description: >-
  Produce tutoriales técnicos y videos explicativos largos (120 a 300 segundos) en 16:9
  a 24 fps usando HTML/SVG puro en modo Estudio Tech, cajas de código con foco animado
  por línea y retraso sincronizado de audio/subtítulos (adelay + apad) en FFmpeg.
---

# Tutorial Largo con Código (2–4 min)

## Overview
Estándar optimizado para videos instructivos de `2` a `4` minutos (procesos paso a paso, arquitectura web, XML/SCORM o código JavaScript) con peso controlado y alta nitidez.

## Dependencies
- `explainer-video` (guión, storyboard, locución Edge TTS, subtítulos Whisper y QA).
- `edtech-moodle-video` (cuando el contenido trate sobre Moodle o paquetes SCORM).
- `scripts/utilidades_video.py` (subcomando `validar-srt` con `--shift-ms`).

## Estándares técnicos
- **FPS:** renderizá a `24 fps` (`--fps 24 --low-memory-mode`) en lugar de `30 fps` para acelerar el render y mantener el tamaño liviano.
- **Visuales livianos:** preferí escenas `100%` HTML/SVG en modo *Estudio Tech* (`#0B0F19`–`#101723`) frente a infografías rasterizadas con zoom continuo (un video de `4 min` en HTML/SVG pesa `~12 MB`, frente a `~49 MB` con infografías).
- **Cajas de código:** mostrá bloques breves (XML, JS o HTML) con resaltado progresivo por línea (`.code-line.focus*`) sincronizado con la frase de la locución que explica cada parte.
- **Voz instructiva:** redactá en segunda persona (voseo rioplatense) para enseñar paso a paso.

## Workflow

### 1. Planificación de etapas
- Dividí el video en `5–8` etapas con una barra de progreso o indicador de etapa visible (`.step-bar`).
- Calculá el guión a `~2,5` palabras/s y reservá una intro visual breve (`1,5–3,0 s`) y cierre (`2–4 s`) si el video lleva título animado o placa de marca.

### 2. Audio con intro silenciosa (`adelay`)
- Generá `trabajo_<nombre>\voz.mp3` con Edge TTS y medí su duración exacta con `ffprobe`.
- Definí `TOTAL_S = delay_s + duracion_voz + cierre_s`.
- Al ensamblar en FFmpeg, aplicá:
  ```powershell
  ffmpeg -y -i trabajo_<nombre>\raw.mp4 -i trabajo_<nombre>\voz.mp3 `
    -filter_complex "[1:a]adelay=1500|1500,apad=whole_dur=240[a]" `
    -map 0:v -map "[a]" -vf "subtitles=trabajo_<nombre>/voz_shift.srt:charenc=UTF-8:force_style='...'" `
    -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart exportados\<nombre>.mp4
  ```

### 3. Sincronización de SRT
- Corré Whisper sobre `voz.mp3`, corregí términos técnicos (`SCORM 1.2`, `imsmanifest.xml`, `JSON`, `RAG`, `NotebookLM`, etc.) y desplazá los timestamps con el mismo valor de `adelay`:
  ```powershell
  .\.venv\Scripts\python.exe scripts\utilidades_video.py validar-srt `
    --input trabajo_<nombre>\voz.srt `
    --output trabajo_<nombre>\voz_shift.srt `
    --shift-ms 1500 `
    --max-dur 237
  ```

### 4. Render y QA
- Renderizá con `--fps 24 --low-memory-mode`.
- En GSAP, cualquier rotación dentro de `<svg>` debe usar `svgOrigin: "cx cy"`.
- Extraé al menos 4 fotogramas PNG (intro, una caja de código con foco, transición media y cierre) para revisar legibilidad, sincronización visual y peso final.

## Common Mistakes
- Aplicar `adelay` en FFmpeg y olvidar `--shift-ms` en el `.srt` (desfasa todos los subtítulos).
- Usar `30 fps` e infografías gigantes con zoom continuo en videos de 3–4 min (dispara el peso y el tiempo de render).
- Olvidar `apad=whole_dur=TOTAL`, lo que corta el audio o desacopla la duración final del video.
