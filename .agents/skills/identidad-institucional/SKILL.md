---
name: identidad-institucional
description: >-
  Aplica logos institucionales (carpeta referencias en bruto/logo/), paletas oficiales
  (EDUC·AI, Gobierno de Mendoza u otras marcas), recorte limpio de fotografías,
  zócalos fijos y placas de cierre en videos 9:16 y 16:9 generados con HyperFrames y FFmpeg.
---

# Identidad Institucional

## Overview
Procedimiento para integrar imagen de marca oficial en Reels (`9:16`) y Cápsulas (`16:9`) sin improvisar colores ni recortar logos.

## Dependencies
- `explainer-video` (flujo de guión, storyboard, audio, subtítulos y QA en MP4).
- `scripts/utilidades_video.py` (subcomando `hex-a-bgr` para calcular el color de caja de subtítulos `libass`).

## Paletas verificadas
- **EDUC·AI**
  - Índigo base: `#2B1F68` (BGR con alfa `D9`: `&HD9681F2B`)
  - Violeta secundario: `#5A52FF`
  - Magenta acento: `#FF2D55`
  - Naranja acento: `#FF8F45`
  - Activos en `referencias en bruto/logo/`: `zocalo educai OK.jpg` (encabezado/zócalo fijo) y `3redesnuevo.jpg` (placa de cierre).
- **Gobierno de Mendoza**
  - Azul marino base: `#182952` (BGR con alfa `D9`: `&HD9522918`)
  - Dorado arena: `#B69F78`
  - Celeste institucional: `#4FA8DC`

## Workflow

### 1. Inventario de activos
- Listá `referencias en bruto/logo/` y las imágenes adjuntas por el usuario.
- Si falta un archivo o no está definida la paleta oficial, pedile confirmación al usuario antes de inventar colores.

### 2. Extracción y conversión de color
- Elegí 1 color base oscuro/claro, 1 secundario y 1–2 acentos fieles al logo o carrusel.
- Calculá el color BGR para FFmpeg `force_style` con:
  ```powershell
  .\.venv\Scripts\python.exe scripts\utilidades_video.py hex-a-bgr --hex "#2B1F68" --alpha D9 --output trabajo_<nombre>\color_sub.json
  ```

### 3. Recorte y encuadre de fotos reales
- Cuando adaptes placas o fotos de un carrusel, recortá previamente con FFmpeg (`-vf "crop=w:h:x:y"`) dentro de `trabajo_<nombre>/` y verificá que no queden bordes ni textos cortados.

### 4. Composición de marca (`9:16` y `16:9`)
- **Zócalo superior fijo:** mantenelo en un área reservada para que ningún titular, tarjeta ni logo animado lo pise.
- **Placa de cierre:** reservá `2,5–4 s` al final para `3redesnuevo.jpg` (o la placa institucional indicada), sin subtítulos superpuestos.
- **Subtítulos:** mantené el color de caja en BGR coherente con el color base de la marca.

### 5. QA visual
- Revisá al menos 3 fotogramas PNG: arranque (zócalo legible), escena media (contraste y fotos bien encuadradas) y cierre (placa de redes completa sin subtítulos encima).

## Common Mistakes
- Usar valores RGB en `force_style` de `libass` en lugar de BGR (`&HAABBGGRR`).
- Mezclar el modo *Editorial Papel* o *Estudio Tech* con colores de marca en la misma pantalla.
- Superponer subtítulos sobre el zócalo o la placa final de redes.
