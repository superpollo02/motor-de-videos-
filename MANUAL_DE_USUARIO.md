# Manual de Usuario — Estudio Reels

Guía práctica para grabar, locutar, subtitular, animar y exportar videos verticales (`9:16`) y horizontales (`16:9`) de forma 100% local en `F:\proyectos antigrtavity\estudio reels`.

> Para el arranque rápido y el protocolo operativo resumido, consultá [README.md](./README.md).

---

## 1. Mapa de herramientas

| Herramienta | Para qué se usa | Cómo se ejecuta |
|---|---|---|
| **OpenScreen CLI** | Grabar pantalla o ventana con telemetría de cursor y exportar con zoom automático (`--auto-zoom`) | `openscreen.exe` o `.\scripts\*.ps1` |
| **Edge TTS** | Generar voz en off en español (`.mp3`) | `.\.venv\Scripts\edge-tts.exe` |
| **Whisper** | Transcribir audio a subtítulos con marcas de tiempo (`.srt`) | `.\.venv\Scripts\whisper.exe` |
| **HyperFrames** | Renderizar animaciones, títulos y placas HTML/GSAP a MP4 | `.\node_modules\.bin\hyperframes.cmd` |
| **FFmpeg / FFprobe** | Unir audio y video, cortar, convertir y quemar subtítulos `.srt` | `ffmpeg` / `ffprobe` (global) |
| **Skill `/edtech-moodle-video`** | Reglas para tutoriales Moodle, barra de pasos, cursor virtual y mezcla de audio | `.agents/skills/edtech-moodle-video/SKILL.md` |
| **Skill `explainer-video`** | Guión natural, storyboard en 5 campos, diccionario `SAY`, subtítulos y entrega solo MP4 | `.agents/skills/explainer-video/SKILL.md` |
| **Perfil del estudio** | Preferencias por defecto (formato, voz, estilo, duración, subtítulos) | [perfil.md](./perfil.md) |

### Carpetas del proyecto
- `referencias en bruto/capturas/`: grabaciones `.openscreen`, telemetría `.cursor.json` y videos de referencia.
- `estilos/`: plantillas, paletas y hojas de contacto en `estilos/analisis_referencias/`.
- `exportados/`: únicamente videos finales `.mp4` / `.gif` listos para entregar o publicar.
- `scripts/`: scripts PowerShell helper para OpenScreen.
- `trabajo_<nombre>/`: carpeta temporal para composiciones y audio intermedio; se elimina al aprobar el QA.
- `.venv/`: entorno virtual Python `3.11.14` (aísla `openai-whisper`, `torch` CPU y `edge-tts` de Python `3.14`).

---

## 2. Flujo A — Demo de pantalla con OpenScreen y auto-zoom

Ideal para tutoriales rápidos, walkthroughs de software o demos de Moodle.

### Paso 1: Verificar fuentes disponibles
```powershell
openscreen.exe sources
```
Lista pantallas (`--display`), títulos de ventanas (`--window`), micrófonos y cámaras.

### Paso 2: Grabar la captura
```powershell
.\scripts\grabar_openscreen.ps1 -Nombre "demo_moodle" -Duracion 20
```
Parámetros disponibles en `scripts/grabar_openscreen.ps1`:

| Parámetro | Por defecto | Uso |
|---|---|---|
| `-Nombre` | `captura_YYYYMMDD_HHMMSS` | Nombre base del archivo `.openscreen` en `referencias en bruto/capturas/` |
| `-Duracion` | `10` | Duración en segundos |
| `-Display` | `0` | Índice de monitor (si no usás `-Ventana`) |
| `-Ventana` | `""` | Captura la primera ventana cuyo título contenga este texto |
| `-Mic` | off | Graba el micrófono predeterminado |
| `-AudioSistema` | off | Graba el audio del sistema |
| `-Cursor` | `editable-overlay` | `editable-overlay` (permite auto-zoom y cursor estilizado) o `system` |

Ejemplo grabando una ventana específica con audio de sistema:
```powershell
.\scripts\grabar_openscreen.ps1 -Nombre "aula_moodle" -Duracion 30 -Ventana "Chrome" -AudioSistema
```

### Paso 3 (opcional): Generar voz en off con Edge TTS
```powershell
.\.venv\Scripts\edge-tts.exe --voice es-AR-ElenaNeural --rate="+10%" --text "En este video vemos cómo ingresar al aula virtual." --write-media ".\referencias en bruto\capturas\demo_moodle.mp3"
```

### Paso 4: Exportar a `exportados/`
```powershell
.\scripts\exportar_openscreen.ps1 `
  -Proyecto ".\referencias en bruto\capturas\demo_moodle.openscreen" `
  -Calidad good `
  -Fps 30 `
  -AutoZoom `
  -Audio ".\referencias en bruto\capturas\demo_moodle.mp3" `
  -AudioMode replace
```
Parámetros disponibles en `scripts/exportar_openscreen.ps1`:

| Parámetro | Por defecto | Uso |
|---|---|---|
| `-Proyecto` | obligatorio | Ruta al archivo `.openscreen` |
| `-Salida` | `exportados/<nombre>.mp4` | Ruta de salida personalizada (`.mp4`, `.gif`, `.wav`, `.m4a`) |
| `-Calidad` | `good` | `medium` (720p), `good` (1080p) o `source` (resolución nativa) |
| `-Fps` | `30` | `24`, `30` o `60` |
| `-AutoZoom` | off | Agrega zooms automáticos sobre los clics registrados |
| `-Audio` | `""` | Pista externa `.mp3`, `.wav` o `.m4a` |
| `-AudioMode` | `mix` | `mix` (conserva audio original al 40%) o `replace` (reemplaza) |
| `-AudioOffset` | `0` | Retardo en segundos antes de iniciar la pista externa |

---

## 3. Flujo B — Reel / Video animado con HyperFrames + Voz + Subtítulos

Ideal para Reels verticales (`1080×1920`), intros, placas de título y anuncios.

### Paso 1: Generar la locución (Edge TTS)
```powershell
New-Item -ItemType Directory -Force -Path ".\trabajo_reel" | Out-Null
.\.venv\Scripts\edge-tts.exe `
  --voice es-AR-ElenaNeural `
  --rate="+12%" `
  --text "Motor de video listo. Las cuatro herramientas funcionan." `
  --write-media ".\trabajo_reel\voz.mp3"

ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 ".\trabajo_reel\voz.mp3"
```

### Paso 2: Transcribir subtítulos (Whisper)
```powershell
.\.venv\Scripts\whisper.exe ".\trabajo_reel\voz.mp3" `
  --model base `
  --language es `
  --output_format srt `
  --output_dir ".\trabajo_reel" `
  --fp16 False
```
El modelo `base` ya está descargado localmente. `--fp16 False` evita advertencias en CPU.

### Paso 3: Crear y renderizar la animación HTML (HyperFrames)
El archivo HTML debe definir un contenedor raíz con los metadatos de la composición:
```html
<div id="root" data-composition-id="main" data-start="0" data-duration="5" data-width="1080" data-height="1920" data-fps="30">
  <!-- Tu contenido animado -->
</div>
```
Y registrar el timeline GSAP pausado en `window.__timelines["main"] = tl; tl.seek(0);`.

Renderizar a MP4:
```powershell
.\node_modules\.bin\hyperframes.cmd render `
  -c ".\trabajo_reel\index.html" `
  -o ".\trabajo_reel\video_sin_audio.mp4" `
  --low-memory-mode `
  --fps 30
```
> Usá `--low-memory-mode` cuando haya poca RAM libre (fuerza 1 worker y evita cierres inesperados de Chrome).

### Paso 4: Unir video, voz y quemar subtítulos (FFmpeg)
```powershell
ffmpeg -y `
  -i "trabajo_reel/video_sin_audio.mp4" `
  -i "trabajo_reel/voz.mp3" `
  -vf "subtitles=trabajo_reel/voz.srt:charenc=UTF-8:force_style='FontName=Segoe UI,FontSize=15,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BackColour=&H80000000,BorderStyle=3,Outline=2,Shadow=0,Alignment=2,MarginV=42'" `
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p `
  -c:a aac -b:a 192k -t 5 -movflags +faststart `
  "exportados/mi_reel.mp4"
```
> Mantené rutas **relativas con barras `/`** dentro del filtro `subtitles=` para evitar errores de escape con `C:\` o `F:\`. Revisá que cada marca de tiempo tenga formato completo `HH:MM:SS,mmm` y recordá que en `force_style` de `libass` los colores van en orden **BGR** (`&HAABBGGRR`, no RGB). Por ejemplo, `#182952` se escribe `&HD9522918`.

### Paso 5: Control de calidad visual (QA)
Extraé 1 o 2 fotogramas y revisalos antes de publicar:
```powershell
ffmpeg -y -ss 00:00:01.2 -i "exportados/mi_reel.mp4" -frames:v 1 "trabajo_reel/qa_1s.png"
ffmpeg -y -ss 00:00:03.2 -i "exportados/mi_reel.mp4" -frames:v 1 "trabajo_reel/qa_3s.png"
```
Confirmá duración, resolución y streams:
```powershell
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 "exportados/mi_reel.mp4"
```

---

## 4. Flujo C — Tutoriales EdTech / Moodle

Al pedirle al agente un video educativo o tutorial Moodle con `/edtech-moodle-video`, se aplican automáticamente estas reglas (definidas en `.agents/skills/edtech-moodle-video/SKILL.md`):
- Barra de progreso de pasos persistente (`.step-bar` con estados activo y completado).
- Cursor virtual animado (`#virtual-cursor`) con efecto de clic.
- Atributos `data-layout-allow-overlap="true"` y `data-layout-allow-occlusion="true"` en simulaciones de drag-and-drop o sellos.
- Música de fondo baja (`data-volume="0.15"` a `"0.25"`) para no tapar la locución.

---

## 5. Flujo D — Explainer narrado (solo MP4)

Basado en `.agents/skills/explainer-video/SKILL.md` y tus valores por defecto en [perfil.md](./perfil.md). El entregable final es siempre un `.mp4` en `exportados/`: los archivos HTML intermedios que usa HyperFrames se borran al terminar el QA.

### Cómo arrancarlo
Pedí un video o explainer con tu tema. El agente:
1. Resume `perfil.md` en una línea y confirma si usa esos valores.
2. Muestra el guión por bloques y un storyboard de una línea por escena con 5 campos: **héroe**, **palabra clave**, **escala**, **continuidad** e **imagen final**.
3. Espera tu OK (si decís "hacelo directo", saltea la espera).

### Diccionario `SAY` para TTS
Antes de pasar el texto a Edge TTS, años, cifras y siglas se reescriben como se pronuncian:
- `2026` → `dos mil veintiséis`
- `RAG` → `erre a ge`
- `PJ` → `pe jota` (o `peronismo`)
- `FV` → `Frente Verde`

### Regla híbrida de pantalla y subtítulos
- **Explainer narrado:** máximo 4 palabras en pantalla por escena (sin contar subtítulos) y sin emojis Unicode.
- **Balances, placas y datos:** se permiten cifras y etiquetas cortas cuando aportan lectura directa.
- **Subtítulos:** simples de 2 a 4 palabras por defecto; podés pedir **karaoke** (resaltado palabra por palabra) en un video puntual o cambiarlo en `perfil.md`.

### Limpieza de temporales
Al cerrar el QA, la carpeta `trabajo_<nombre>/` se elimina automáticamente. Si hoy ya no necesitás las carpetas de pruebas anteriores (`prueba_motor/`, `trabajo_curaduria/`, `trabajo_mendoza/`, `trabajo_electoral/`), podés pedir su limpieza manteniendo intactos los videos de `exportados/`.

---

## 6. Código fuente de OpenScreen (opcional)

El fork de OpenScreen permanece fuera de esta carpeta en `C:\Users\mfischer\Documents\antigravitiy proyectos\openscreen`.
- Para ver o editar ambos proyectos juntos sin mezclarlos, abrí [estudio-reels.code-workspace](./estudio-reels.code-workspace).
- **No** hace falta compilar el repositorio fuente para grabar o exportar: los scripts usan `openscreen.exe` ya instalado desde Microsoft Store.

---

## 7. Solución de problemas frecuentes

| Problema | Causa | Solución |
|---|---|---|
| `npm.ps1` o `npx.ps1` no se puede cargar | Política de ejecución de PowerShell | Usar `npm.cmd`, `npx.cmd` o `.\node_modules\.bin\hyperframes.cmd` |
| `whisper` o `edge-tts` no se reconocen | Están instalados dentro de `.venv` | Invocar con `.\.venv\Scripts\whisper.exe` y `.\.venv\Scripts\edge-tts.exe` |
| `hyperframes doctor` marca memoria baja | RAM disponible < 2 GB | Agregar `--low-memory-mode` al comando `render` |
| Tildes corruptas (`vÃ­deo`) al quemar `.srt` | Falta codificación UTF-8 en `subtitles` | Incluir `:charenc=UTF-8` en el filtro `subtitles=` |
| Error de ruta en `ffmpeg -vf subtitles=...` | Dos puntos `:` del disco Windows (`F:\`) | Usar ruta relativa con `/` (`carpeta/voz.srt`) |
| `Unable to open ...srt` en `libass` | Marca de tiempo incompleta (falta `00:` al inicio) | Verificar que todos los bloques usen `HH:MM:SS,mmm` |
| Color equivocado en la caja de subtítulos | `force_style` usa orden **BGR** (`&HAABBGGRR`), no RGB | Invertir pares R y B (ej. `#182952` → `&HD9522918`, `#1E242B` → `&HD92B241E`) |
| `torch` / `whisper` falla al instalar en Python global | Python global es `3.14` | Usar siempre el `.venv` creado con Python `3.11.14` |
