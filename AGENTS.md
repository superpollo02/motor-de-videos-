# AGENTS.md — Convenciones aprendidas de `estudio reels`

Reglas operativas para cualquier agente que trabaje en `F:\proyectos antigrtavity\estudio reels`.

## 1. Comandos y entorno en Windows / PowerShell
- **PowerShell bloquea `.ps1` de npm/npx**: nunca ejecutes `npm` ni `npx` a secas; usá `npm.cmd`, `npx.cmd` o `.\node_modules\.bin\hyperframes.cmd`.
- **Python aislado en `.venv` (3.11.14)**: `openai-whisper`, `torch` (`2.16.0+cpu`) y `edge-tts` viven en `.venv`. Invocalos siempre como `.\.venv\Scripts\whisper.exe` y `.\.venv\Scripts\edge-tts.exe` (no uses el Python global `3.14` para Whisper/Torch).
- **FFmpeg / FFprobe**: `9.0.2-full_build` disponible globalmente como `ffmpeg` y `ffprobe`.

## 2. Protocolo de producción de video
1. Generá primero la locución con **Edge TTS** (`es-AR-ElenaNeural` por defecto si no se especifica voz) y medí su duración con `ffprobe` antes de fijar `data-duration` en HyperFrames.
2. Generá los subtítulos con **Whisper** sobre el audio real (`--model base --language es --output_format srt --fp16 False`).
3. Al renderizar con **HyperFrames**, usá `--low-memory-mode` cuando la memoria disponible reportada por `hyperframes doctor` sea baja.
4. En **FFmpeg**, al quemar subtítulos `.srt` en Windows:
   - Usá siempre rutas relativas con `/` (ej. `subtitles=carpeta/voz.srt`) para evitar errores de escape con la letra de unidad (`F:\`).
   - Agregá `:charenc=UTF-8` para preservar tildes y `ñ`.
   - Exportá en `libx264`, `-pix_fmt yuv420p`, `aac`, `-movflags +faststart`.
5. **QA obligatorio antes de entregar**: verificá metadata con `ffprobe` y extraé al menos 2 fotogramas PNG para inspeccionar visualmente márgenes, encuadre y subtítulos.
6. Guardá los entregables finales en `exportados/` y las capturas de OpenScreen en `referencias en bruto/capturas/`.

## 3. Integración con OpenScreen
- Usá `openscreen.exe` (ya instalado en Windows vía Microsoft Store) y los helpers `scripts/grabar_openscreen.ps1` y `scripts/exportar_openscreen.ps1`.
- **No** copies ni compiles el repositorio fuente `C:\Users\mfischer\Documents\antigravitiy proyectos\openscreen` dentro de este workspace (se vincula aparte mediante `estudio-reels.code-workspace`).

## 4. Videos EdTech / Moodle
- Cuando la tarea sea un tutorial o promo de Moodle/EdTech, seguí `.agents/skills/edtech-moodle-video/SKILL.md` (`.step-bar`, `#virtual-cursor`, `data-layout-allow-overlap="true"`, `data-layout-allow-occlusion="true"`, y música de fondo en `0.15`–`0.25`).

## 5. Documentación del proyecto
- `README.md`: stack, protocolo operativo estándar (SOP) y arranque rápido.
- `MANUAL_DE_USUARIO.md`: guía detallada por flujo, tabla de parámetros y solución de problemas.

## 6. Hoja de estilo para Reels y Cápsulas (aprobada)
Aplicar solo el ritmo y la forma (nunca copiar textos, música ni imágenes de referencia):

### Formato y ritmo
- **Reel vertical (`9:16`, `1080×1920`, `30 fps`)**: duración ideal `45–65 s`; bloques visuales de `6–10 s` (acelerar a `3–5 s` en el cierre/CTA).
- **Cápsula horizontal (`16:9`, `1920×1080`, `30 fps`)**: `45–60 s` divididos en `3–4` etapas de `10–15 s` con indicador de progreso visible.
- **Transiciones**: limpias (entrada escalonada de elementos, `fade` + desplazamiento corto de `0.3–0.5 s`), sin cortes bruscos ni zooms agresivos innecesarios.

### Tipografía y movimiento de texto
- **Sans-serif geométrica/limpia** (`Segoe UI` o equivalente del sistema) para cuerpo, tarjetas y subtítulos; **serif** editorial solo en modo *Editorial Papel*.
- **Un solo foco por pantalla**: titular breve + máximo `2–4` tarjetas o `1` esquema simple.
- **Subtítulos**: frases cortas de `2–4 palabras` en el tercio inferior (caja sutil o contraste alto) y `1` palabra clave resaltada en color de acento cuando la narración enfatiza un concepto.

### Paleta (elegir 1 modo por video, sin mezclar)
- **Modo Claro — Editorial Papel (preferido para Reels `9:16`)**:
  - Fondo `#F4EFE4`, texto `#1E242B`, acento `#1F6E6C` (petróleo) o `#E07A4D` (terracota), soporte `#8E8A80`.
  - Pizarra oscura opcional `#384148` solo para diagramas puntuales.
- **Modo Oscuro — Estudio Tech (preferido para Cápsulas `16:9` y demos)**:
  - Fondo `#0B0F19`–`#101723`, texto `#F8FAFC`, bordes/acentos `#38BDF8` (info), `#10B981` (correcto/acción), `#F59E0B` (énfasis/etapa).

### Audio y entrada de sonidos
- **Entrada de voz**: dentro del primer segundo (`0.0–0.6 s`); evitar intros mudas largas.
- **Niveles**: voz clara entre `-18` y `-22 dB` medios (picos bajo `-1.5 dB`); si hay música de fondo, mantenerla baja (`data-volume="0.15"`–`"0.25"` en HyperFrames) sin tapar la locución.
- **Pausas**: micro-respiros de `0.35–0.6 s` solo en cambios de bloque/etapa.
- **Efectos puntuales** (si se usan): sutiles al aparecer una tarjeta nueva, marcar aciertos o cambiar de etapa.

## 7. Capacidades explainer (salida exclusiva MP4)
Seguir `.agents/skills/explainer-video/SKILL.md` y leer `perfil.md` antes de cada video nuevo:
- **Perfil y compuerta previa:** resumir `perfil.md` en una línea y mostrar guión + storyboard de una línea por escena (héroe, palabra clave, escala, continuidad e imagen final) esperando OK antes de renderizar, salvo que el usuario diga "hacelo directo".
- **Diccionario `SAY`:** convertir años, cifras y siglas a lectura hablada antes de ejecutar Edge TTS.
- **Modo híbrido de pantalla:** máximo 4 palabras por escena en explainers narrados (sin emojis Unicode); permitir cifras y etiquetas cortas cuando se adaptan balances o placas de datos.
- **Subtítulos FFmpeg:** validar siempre timestamps completos `HH:MM:SS,mmm` y recordar que `force_style` de `libass` usa orden de color **BGR** (`&HAABBGGRR`).
- **Entrega sin HTML:** el único producto final es un `.mp4` en `exportados/`. Tras aprobar el QA (`ffprobe` + fotogramas PNG), eliminar la carpeta temporal `trabajo_<nombre>/` y su HTML interno, salvo que el usuario pida conservarla.

## 8. Lecciones operativas aprendidas (QA, fuentes y código)
- **Rotación SVG en GSAP:** en HyperFrames headless, evitar `transform-origin` por CSS sobre `<g>` dentro de `<svg>`; usar siempre `svgOrigin: "cx cy"` en GSAP para que el giro quede centrado.
- **Validación y desplazamiento de SRT:** antes de quemar subtítulos, correr `.\.venv\Scripts\python.exe scripts\utilidades_video.py validar-srt` para normalizar marcas sin prefijo `00:` (ej. `00:41,200` → `00:00:41,200`), recortar alucinaciones finales de Whisper que excedan la duración real del audio y aplicar `--shift-ms` si el video usa `adelay`.
- **Lectura segura de HTML narrados:** antes de analizar un `.html` con audio o imágenes embebidas, quitar blobs `data:audio/...` y `data:image/...` con `scripts\utilidades_video.py limpiar-html` para no saturar el contexto.
- **Enfoque instructivo vs. descriptivo:** cuando el usuario pide *enseñar a usar* una herramienta o proceso, redactar el guión en segunda persona (voseo rioplatense) paso a paso, nunca como resumen en tercera persona.
- **Solapamiento y márgenes en animaciones:** en transiciones de intercambio de tarjetas (`±px`), dar separación extra y comprobar visualmente con fotogramas PNG en el punto de cruce.
- **Skills complementarias del repo:**
  - Logos, paletas oficiales y placas de cierre: `.agents/skills/identidad-institucional/SKILL.md`.
  - Tutoriales técnicos de 2–4 min (`24 fps`, cajas de código y `adelay`): `.agents/skills/tutorial-largo-codigo/SKILL.md`.
