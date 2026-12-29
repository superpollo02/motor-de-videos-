# Estudio Reels — Asistente y Motor Local de Video

Entorno local para producir reels, cápsulas, tutoriales técnicos y demos de pantalla usando **HyperFrames**, **Edge TTS**, **Whisper**, **FFmpeg** y **OpenScreen**.

El único entregable final de cada pedido es un archivo `.mp4` listo para publicar dentro de `exportados/`.

---

## Asistente interactivo: ¿qué video querés hacer hoy?

Cuando abras este proyecto en Antigravity, podés escribirme el **número de la opción** junto con tu archivo o idea. Yo te voy a guiar paso a paso con el guión, el diseño y el control de calidad antes de entregar el `.mp4`.

| Opción | Qué produce | Formato típico | Duración | Skill que se activa |
|---|---|---|---|---|
| **1** | **Reel vertical** (redes, balance, resumen rápido) | `9:16` (`1080×1920`, `30 fps`) | `45–65 s` | `explainer-video` |
| **2** | **Cápsula horizontal** (clase, módulo, presentación) | `16:9` (`1920×1080`, `30 fps`) | `45–90 s` | `explainer-video` |
| **3** | **Tutorial largo con código** (proceso técnico, XML/JS, SCORM) | `16:9` (`1920×1080`, `24 fps`) | `120–240 s` | `tutorial-largo-codigo` |
| **4** | **Video con identidad institucional** (zócalo, logo y placa de redes) | `9:16` o `16:9` | `45–240 s` | `identidad-institucional` |
| **5** | **Demo de pantalla / EdTech / Moodle** (cursor y zoom real) | `16:9` o `9:16` | `15–120 s` | `edtech-moodle-video` + OpenScreen |
| **6** | **Revisar o reparar el entorno local** (FFmpeg, Whisper, RAM, HyperFrames) | Diagnóstico | — | `AGENTS.md` |

---

## Cómo dialogar con el agente (prompts copiables)

Copiá cualquiera de estos modelos y reemplazá lo que está entre corchetes `[...]`:

- **Opción 1 — Reel vertical**
  > `Opción 1: hacé un reel vertical de 55 segundos a partir de @[ruta/del/archivo]. Tono cercano, modo Editorial Papel y subtítulos limpios.`

- **Opción 2 — Cápsula horizontal**
  > `Opción 2: creá una cápsula 16:9 explicativa e instructiva (enseñando paso a paso) basada en @[ruta/del/archivo]. Usá modo Estudio Tech.`

- **Opción 3 — Tutorial largo con código**
  > `Opción 3: prepará un video descriptivo de 200 segundos en 16:9 explicando cómo pasar @[ruta/del/archivo] a SCORM 1.2. Usá 24 fps, bloques de código animados e intro visual de 1,5 segundos.`

- **Opción 4 — Video con logo y paleta de marca**
  > `Opción 4: armá un reel y una cápsula usando las imágenes de @[referencias en bruto/logo] como zócalo fijo y placa de cierre, con el tema @[ruta/del/archivo].`

- **Opción 5 — Demo de pantalla**
  > `Opción 5: grabá 20 segundos de pantalla mostrando [acción en Moodle o web] con OpenScreen, agregá voz en español y exportá el MP4 con zoom automático.`

- **Opción 6 — Diagnóstico rápido**
  > `Opción 6: verificá si HyperFrames, FFmpeg, Whisper, Edge TTS y OpenScreen están funcionando bien y decime qué falta.`

> **Atajo:** si ya tenés todo decidido y no querés revisar el guión antes de renderizar, agregá `"hacelo directo"` al final del mensaje.

---

## Árbol de decisión rápido

| Si tu fuente o pedido es... | Elegí | Estilo recomendado | Detalle clave |
|---|---|---|---|
| Idea corta, carrusel o resumen para Instagram/TikTok | `9:16`, `30 fps`, `45–65 s` | *Editorial Papel* (`#F4EFE4`) | Un foco por pantalla, subtítulos de 2–4 palabras |
| Tema educativo, curso o presentación de 1–1,5 min | `16:9`, `30 fps`, `45–90 s` | *Estudio Tech* (`#0B0F19`) | Barra de progreso por etapas (`.step-bar`) |
| Explicación técnica de 2–4 min o muestra de código | `16:9`, `24 fps`, `120–240 s` | *Estudio Tech* HTML/SVG puro | Más liviano que infografías (`~12 MB` en 4 min) |
| Pieza oficial con logo en `referencias en bruto/logo/` | `9:16` o `16:9` | Paleta de marca (ej. EDUC·AI o Mendoza) | Zócalo fijo arriba y `3redesnuevo.jpg` al cierre |
| Mostrar cómo hacer clic en una web o Moodle | `16:9` (o `9:16`) | OpenScreen + `edtech-moodle-video` | Zoom automático y cursor virtual |
| Archivo `.html` narrado con audio/imágenes embebidas | Cualquiera | Limpiar Base64 primero | Usar `scripts\utilidades_video.py limpiar-html` |

---

## Qué hace el agente en cada paso (compuertas de aprobación)

1. **Revisión de perfil y fuente:** lee [perfil.md](./perfil.md) y lo resume en una línea. Si adjuntaste un `.html` narrado con Base64, lo limpia antes de analizarlo.
2. **Propuesta de guión y storyboard (pausa para tu OK):**
   - Te muestra el **guión por bloques** (`~2,5` palabras/s) en voseo rioplatense si el video enseña a usar algo.
   - Te muestra un **storyboard de 1 línea por escena** con 5 campos: *héroe*, *palabra clave*, *escala*, *continuidad* e *imagen final*.
   - **Espera tu confirmación** antes de generar voz o renderizar (salvo que digas `"hacelo directo"`).
3. **Producción de audio y subtítulos:** genera `voz.mp3` con Edge TTS (aplicando diccionario `SAY` para años, cifras y siglas), mide su duración real con `ffprobe`, transcribe con Whisper y valida/desplaza el `.srt` con `scripts\utilidades_video.py validar-srt`.
4. **Render y ensamblaje:** renderiza con HyperFrames (`--low-memory-mode`) y une video + audio + subtítulos quemados en FFmpeg (`libx264`, `yuv420p`, `aac`, `charenc=UTF-8`, colores BGR `&HAABBGGRR`).
5. **Control de calidad (QA), entrega y limpieza:** verifica metadata con `ffprobe`, revisa fotogramas PNG (arranque, cruces de tarjetas y cierre), guarda el `.mp4` final en `exportados/` y borra `trabajo_<nombre>/`.

---

## Documentación y skills del proyecto

- **Manual detallado y solución de problemas**: [MANUAL_DE_USUARIO.md](./MANUAL_DE_USUARIO.md)
- **Reglas operativas del agente**: [AGENTS.md](./AGENTS.md)
- **Perfil por defecto de videos**: [perfil.md](./perfil.md)
- **Skills locales** (`.agents/skills/`):
  - [explainer-video](./.agents/skills/explainer-video/SKILL.md) — narrativa, storyboard, SAY, subtítulos y QA solo MP4.
  - [identidad-institucional](./.agents/skills/identidad-institucional/SKILL.md) — logos (`referencias en bruto/logo/`), paletas oficiales y placas de cierre.
  - [tutorial-largo-codigo](./.agents/skills/tutorial-largo-codigo/SKILL.md) — tutoriales de 2–4 min (`24 fps`, cajas de código y `adelay`).
  - [edtech-moodle-video](./.agents/skills/edtech-moodle-video/SKILL.md) — tutoriales y demos para Moodle/SCORM.
- **Helpers en `scripts/`**:
  - `grabar_openscreen.ps1` y `exportar_openscreen.ps1` — captura y exportación con OpenScreen.
  - `utilidades_video.py` — `validar-srt`, `limpiar-html` y `hex-a-bgr` (Python stdlib puro).

---

## Stack instalado y estructura de carpetas

| Herramienta | Versión / Origen | Ejecutable local |
|---|---|---|
| Node.js | `v25.7.0` | `node` / `npm.cmd` / `npx.cmd` |
| HyperFrames | `0.10.81` (`node_modules`) | `.\node_modules\.bin\hyperframes.cmd` |
| FFmpeg / FFprobe | `9.0.2-full_build` (global) | `ffmpeg` / `ffprobe` |
| Python `.venv` | `3.11.14` (via `uv`) | `.\.venv\Scripts\python.exe` |
| Whisper | `openai-whisper 20250625` (`torch 2.16.0+cpu`) | `.\.venv\Scripts\whisper.exe` |
| Edge TTS | `edge-tts 7.4.3` | `.\.venv\Scripts\edge-tts.exe` |
| OpenScreen CLI | Microsoft Store | `openscreen.exe` |

Carpetas principales:
- `referencias en bruto/logo/` — zócalos y placas institucionales versionados en Git (`zocalo educai OK.jpg`, `3redesnuevo.jpg`).
- `referencias en bruto/capturas/` — grabaciones `.openscreen`, telemetría `.cursor.json` y referencias (no se suben a Git).
- `estilos/` — hojas de contacto y referencias visuales (`estilos/analisis_referencias/`).
- `exportados/` — videos finales `.mp4` (no se suben a Git).
- `scripts/` — helpers PowerShell y Python (`utilidades_video.py`).
- `trabajo_<nombre>/` — carpeta temporal de render (se elimina tras aprobar el QA).

---

## Protocolo operativo estándar (SOP)

1. Revisar [perfil.md](./perfil.md), limpiar fuente si es HTML con Base64 y aprobar guión + storyboard.
2. Preparar la base visual (OpenScreen o composición HyperFrames temporal).
3. Aplicar diccionario `SAY`, generar `voz.mp3` con Edge TTS y medir duración con `ffprobe`.
4. Transcribir con Whisper (`--model base --language es --output_format srt --fp16 False`), corregir términos técnicos y pasar por `scripts\utilidades_video.py validar-srt`.
5. Renderizar con HyperFrames (`--low-memory-mode`) y ensamblar con FFmpeg (`charenc=UTF-8`, ruta `/`, color BGR en `force_style`).
6. Verificar con `ffprobe` + fotogramas PNG, guardar el `.mp4` en `exportados/` y borrar `trabajo_<nombre>/`.

---

## Instalación en una PC nueva (Windows / PowerShell)

1. **Prerrequisitos del sistema**
   - **Node.js `>= 22.19`** (https://nodejs.org/)
   - **FFmpeg / FFprobe** en el `PATH` (`winget install --id Gyan.FFmpeg -e`)
   - **`uv`** o **Python `3.11`** (`winget install --id astral-sh.uv -e`)
   - **OpenScreen** desde Microsoft Store (opcional: `winget install --source msstore OpenScreen`)

2. **Clonar e instalar dependencias locales**
   ```powershell
   git clone https://github.com/superpollo02/motor-de-videos-.git
   cd motor-de-videos-

   # Node / HyperFrames (usar npm.cmd si PowerShell bloquea scripts .ps1)
   npm.cmd install

   # Python aislado para Whisper y Edge TTS (evita incompatibilidades con Python 3.13/3.14)
   uv venv --python 3.11 .venv
   uv pip install --python .venv\Scripts\python.exe openai-whisper edge-tts
   ```

3. **Verificar que todo funciona**
   ```powershell
   .\node_modules\.bin\hyperframes.cmd doctor
   ffmpeg -version | Select-Object -First 1
   .\.venv\Scripts\edge-tts.exe --version
   .\.venv\Scripts\python.exe -c "import whisper, torch; print('whisper ok', torch.__version__)"
   .\.venv\Scripts\python.exe scripts\utilidades_video.py --help
   ```

4. **Notas del primer uso**
   - **HyperFrames** descarga `chrome-headless-shell` en el primer render. Si `hyperframes doctor` reporta poca RAM libre, usá `--low-memory-mode`.
   - **Whisper** descarga el modelo `base` (~139 MB) en la primera transcripción.
   - Si PowerShell bloquea `npm.ps1` o `npx.ps1`, usá `npm.cmd`, `npx.cmd` o `.\node_modules\.bin\hyperframes.cmd`.
   - [estudio-reels.code-workspace](./estudio-reels.code-workspace) apunta a la ruta local del código fuente de OpenScreen en la PC original; en otra computadora abrí la carpeta del repo directamente o ajustá esa ruta.

---

## Arranque rápido por CLI

```powershell
# 1. Ver pantallas y ventanas disponibles para OpenScreen
openscreen.exe sources

# 2. Grabar 15 s de pantalla con cursor editable
.\scripts\grabar_openscreen.ps1 -Nombre "demo_moodle" -Duracion 15

# 3. Exportar a exportados/ con zoom automático
.\scripts\exportar_openscreen.ps1 -Proyecto ".\referencias en bruto\capturas\demo_moodle.openscreen" -AutoZoom

# 4. Generar voz en español y subtítulos SRT
.\.venv\Scripts\edge-tts.exe --voice es-AR-ElenaNeural --text "Tu guión aquí." --write-media voz.mp3
.\.venv\Scripts\whisper.exe voz.mp3 --model base --language es --output_format srt --fp16 False

# 5. Validar y desplazar SRT (+1500 ms) o convertir un color hex a BGR para libass
.\.venv\Scripts\python.exe scripts\utilidades_video.py validar-srt --input voz.srt --output voz_limpio.srt --shift-ms 1500
.\.venv\Scripts\python.exe scripts\utilidades_video.py hex-a-bgr --hex "#2B1F68" --alpha D9 --output color_sub.json
```

Para detalles completos de parámetros y solución de problemas, consultá [MANUAL_DE_USUARIO.md](./MANUAL_DE_USUARIO.md).
