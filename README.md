# Estudio Reels

Entorno local para producir reels, tutoriales y videos EdTech/Moodle combinando **OpenScreen**, **HyperFrames**, **Edge TTS**, **Whisper** y **FFmpeg**.

- **Manual completo y solución de problemas**: [MANUAL_DE_USUARIO.md](./MANUAL_DE_USUARIO.md)
- **Reglas del agente para este proyecto**: [AGENTS.md](./AGENTS.md)
- **Perfil por defecto de videos**: [perfil.md](./perfil.md)
- **Skill de explainers (solo MP4)**: [.agents/skills/explainer-video/SKILL.md](./.agents/skills/explainer-video/SKILL.md)
- **Workspace multi-root (con el código fuente de OpenScreen)**: [estudio-reels.code-workspace](./estudio-reels.code-workspace)

---

## Stack instalado y verificado

| Herramienta | Versión / Origen | Ejecutable local |
|---|---|---|
| Node.js | `v25.7.0` | `node` / `npm.cmd` / `npx.cmd` |
| HyperFrames | `0.10.81` (`node_modules`) | `.\node_modules\.bin\hyperframes.cmd` |
| FFmpeg / FFprobe | `9.0.2-full_build` (global) | `ffmpeg` / `ffprobe` |
| Python `.venv` | `3.11.14` (via `uv`) | `.\.venv\Scripts\python.exe` |
| Whisper | `openai-whisper 20250625` (`torch 2.16.0+cpu`) | `.\.venv\Scripts\whisper.exe` |
| Edge TTS | `edge-tts 7.4.3` | `.\.venv\Scripts\edge-tts.exe` |
| OpenScreen CLI | Microsoft Store | `openscreen.exe` |
| Skill Moodle | `edtech-moodle-video` | `.agents/skills/edtech-moodle-video/SKILL.md` |
| Skill Explainer | `explainer-video` (solo MP4) | `.agents/skills/explainer-video/SKILL.md` |
| Perfil guardado | Preferencias por defecto | [perfil.md](./perfil.md) |

## Estructura de carpetas

- `referencias en bruto/capturas/` — grabaciones `.openscreen`, telemetría `.cursor.json` y referencias.
- `estilos/` — plantillas, paletas y hojas de contacto (`estilos/analisis_referencias/`).
- `exportados/` — videos finales `.mp4` / `.gif`.
- `scripts/` — helpers PowerShell (`grabar_openscreen.ps1`, `exportar_openscreen.ps1`).
- `trabajo_<nombre>/` — archivos temporales de render (se borran tras aprobar el QA).

## Modos visuales aprobados
- **Claro — Editorial Papel (`9:16`, `1080×1920`, `30 fps`, `45–65 s`)**: fondo `#F4EFE4`, texto `#1E242B`, acento `#1F6E6C` o `#E07A4D`, pizarra `#384148` para diagramas.
- **Oscuro — Estudio Tech (`16:9`, `1920×1080`, `30 fps`, `45–60 s`)**: fondo `#0B0F19`–`#101723`, texto `#F8FAFC`, acentos `#38BDF8`, `#10B981`, `#F59E0B`.

---

## Protocolo operativo de uso (SOP)

Seguí siempre esta secuencia para cada video:

1. **Revisar `perfil.md` y aprobar guión + storyboard**: confirmar formato (`9:16` o `16:9`), estilo, voz y subtítulos; presentar guión por bloques y storyboard de 1 línea por escena (héroe, palabra clave, escala, continuidad e imagen final) antes de renderizar (salvo que pidas "hacelo directo").
2. **Preparar la base visual**:
   - *Demo de pantalla*: grabar con `.\scripts\grabar_openscreen.ps1` (guarda en `referencias en bruto/capturas/`).
   - *Video animado / explainer*: armar composición temporal en `trabajo_<nombre>/`.
3. **Aplicar diccionario `SAY` y generar locución**: convertir años, cifras y siglas a lectura hablada, crear `voz.mp3` con Edge TTS y medir su duración real con `ffprobe`.
4. **Transcribir y revisar subtítulos**: generar `voz.srt` con Whisper (`--model base --language es --output_format srt --fp16 False`), corregir términos técnicos y verificar marcas `HH:MM:SS,mmm`.
5. **Renderizar y ensamblar**:
   - Con OpenScreen: `.\scripts\exportar_openscreen.ps1 -AutoZoom -Audio ...`.
   - Con HyperFrames + FFmpeg: renderizar con `--low-memory-mode`, luego unir audio y quemar `.srt` con `charenc=UTF-8`, ruta relativa (`/`) y color en orden BGR dentro de `force_style`.
6. **Control de calidad (QA), entrega y limpieza**:
   - Verificar con `ffprobe` resolución, fps, códec (`h264` + `aac` `yuv420p`) y duración.
   - Extraer al menos 2 fotogramas PNG y revisar legibilidad, márgenes, tildes y color de subtítulos.
   - Guardar únicamente el `.mp4` final en `exportados/` y borrar la carpeta temporal `trabajo_<nombre>/` (incluyendo HTML intermedio), salvo que pidas conservarla.

---

## Instalación en una PC nueva (Windows / PowerShell)

1. **Prerrequisitos del sistema**
   - **Node.js `>= 22.19`** (https://nodejs.org/)
   - **FFmpeg / FFprobe** en el `PATH` (`winget install --id Gyan.FFmpeg -e`)
   - **`uv`** o **Python `3.11`** (`winget install --id astral-sh.uv -e`)
   - **OpenScreen** desde Microsoft Store (opcional, solo si usás `scripts/grabar_openscreen.ps1` y `scripts/exportar_openscreen.ps1`: `winget install --source msstore OpenScreen`)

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
   ```

4. **Notas del primer uso**
   - **HyperFrames** descarga automáticamente su navegador headless (`chrome-headless-shell`) en el primer render. Si `hyperframes doctor` informa poca RAM libre, usá `--low-memory-mode`.
   - **Whisper** descarga el modelo `base` (~139 MB) en la primera transcripción.
   - Si PowerShell bloquea `npm.ps1` o `npx.ps1`, usá `npm.cmd`, `npx.cmd` o `.\node_modules\.bin\hyperframes.cmd`.
   - [estudio-reels.code-workspace](./estudio-reels.code-workspace) apunta a la ruta local del código fuente de OpenScreen en la PC original; en otra computadora abrí la carpeta del repo directamente o ajustá esa ruta.

---

## Arranque rápido (< 2 minutos)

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
```

Para detalles completos de parámetros, Flujo B (HyperFrames + FFmpeg), Flujo D (explainer narrado solo MP4) y solución de problemas, consultá [MANUAL_DE_USUARIO.md](./MANUAL_DE_USUARIO.md).
