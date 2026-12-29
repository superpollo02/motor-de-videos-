"""Utilidades CLI para estudio reels (stdlib puro, Python 3.11+).

Subcomandos:
  validar-srt   Normaliza marcas HH:MM:SS,mmm, recorta cues fuera de duracion y aplica shift en ms.
  limpiar-html  Elimina blobs Base64 (data:audio/ y data:image/) para inspeccionar HTML narrados.
  hex-a-bgr     Convierte un color #RRGGBB + alfa hex a formato libass (&HAABBGGRR).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

CUE_RE = re.compile(
    r"^\s*(?:(\d{1,2}):)?(\d{1,2}):(\d{2})[,.](\d{3})\s*-->\s*"
    r"(?:(\d{1,2}):)?(\d{1,2}):(\d{2})[,.](\d{3})\s*$"
)
DATA_URI_RE = re.compile(r"data:(?:audio|image)/[a-zA-Z0-9.+-]+;base64,[A-Za-z0-9+/=]+")
HEX_RE = re.compile(r"^#?([0-9a-fA-F]{6})$")


def _to_ms(h: str | None, m: str, s: str, ms: str) -> int:
    return (int(h or 0) * 3600 + int(m) * 60 + int(s)) * 1000 + int(ms)


def _fmt_ms(total_ms: int) -> str:
    total_ms = max(0, total_ms)
    h, rem = divmod(total_ms, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1_000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def cmd_validar_srt(args: argparse.Namespace) -> None:
    src = Path(args.input)
    dst = Path(args.output)
    if not src.exists():
        raise FileNotFoundError(f"No existe el archivo SRT: {src}")

    raw = src.read_text(encoding="utf-8-sig")
    blocks = re.split(r"\r?\n\s*\r?\n", raw.strip())
    max_ms = int(args.max_dur * 1000) if args.max_dur is not None else None
    shift_ms = args.shift_ms

    kept: list[tuple[int, int, str]] = []
    dropped = 0
    fixed_ts = 0

    for block in blocks:
        lines = [ln.rstrip() for ln in block.splitlines() if ln.strip() != ""]
        if not lines:
            continue
        ts_idx = 1 if len(lines) > 1 and lines[0].strip().isdigit() else 0
        if ts_idx >= len(lines):
            dropped += 1
            continue
        match = CUE_RE.match(lines[ts_idx])
        if not match:
            dropped += 1
            continue

        h1, m1, s1, ms1, h2, m2, s2, ms2 = match.groups()
        if h1 is None or h2 is None:
            fixed_ts += 1

        start_ms = _to_ms(h1, m1, s1, ms1) + shift_ms
        end_ms = _to_ms(h2, m2, s2, ms2) + shift_ms

        if max_ms is not None:
            if start_ms >= max_ms:
                dropped += 1
                continue
            if end_ms > max_ms:
                end_ms = max_ms

        if end_ms <= start_ms:
            dropped += 1
            continue

        text = "\n".join(lines[ts_idx + 1 :]).strip()
        if not text:
            dropped += 1
            continue

        kept.append((start_ms, end_ms, text))

    out_chunks = [
        f"{idx}\n{_fmt_ms(start_ms)} --> {_fmt_ms(end_ms)}\n{text}"
        for idx, (start_ms, end_ms, text) in enumerate(kept, start=1)
    ]
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text("\n\n".join(out_chunks) + ("\n" if out_chunks else ""), encoding="utf-8")

    print(
        f"SRT validado -> {dst} "
        f"(cues={len(kept)}, normalizados={fixed_ts}, descartados={dropped}, shift_ms={shift_ms})"
    )


def cmd_limpiar_html(args: argparse.Namespace) -> None:
    src = Path(args.input)
    dst = Path(args.output)
    if not src.exists():
        raise FileNotFoundError(f"No existe el archivo HTML: {src}")

    content = src.read_text(encoding="utf-8", errors="replace")
    cleaned, count = DATA_URI_RE.subn("[BASE64_OMITIDO]", content)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(cleaned, encoding="utf-8")
    print(f"HTML limpio -> {dst} (blobs_omitidos={count}, bytes={len(cleaned.encode('utf-8'))})")


def cmd_hex_a_bgr(args: argparse.Namespace) -> None:
    match = HEX_RE.match(args.hex.strip())
    if not match:
        raise ValueError(f"Color hex invalido: {args.hex}. Use #RRGGBB.")
    alpha = args.alpha.strip().upper()
    if not re.fullmatch(r"[0-9A-F]{2}", alpha):
        raise ValueError(f"Alfa invalido: {args.alpha}. Use dos digitos hex (ej. D9 o 00).")

    rgb = match.group(1).upper()
    rr, gg, bb = rgb[0:2], rgb[2:4], rgb[4:6]
    libass_color = f"&H{alpha}{bb}{gg}{rr}"

    payload = {
        "hex_rgb": f"#{rgb}",
        "alpha": alpha,
        "libass_bgr": libass_color,
    }
    dst = Path(args.output)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Color libass -> {dst} ({libass_color})")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Utilidades CLI para estudio reels.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_srt = sub.add_parser("validar-srt", help="Valida, normaliza y desplaza un archivo .srt.")
    p_srt.add_argument("--input", required=True, help="Ruta al archivo .srt de entrada.")
    p_srt.add_argument("--output", required=True, help="Ruta al archivo .srt limpio de salida.")
    p_srt.add_argument("--shift-ms", type=int, default=0, help="Desplazamiento en milisegundos.")
    p_srt.add_argument("--max-dur", type=float, default=None, help="Duracion maxima en segundos.")
    p_srt.set_defaults(func=cmd_validar_srt)

    p_html = sub.add_parser("limpiar-html", help="Elimina blobs Base64 de un HTML narrado.")
    p_html.add_argument("--input", required=True, help="Ruta al archivo .html de entrada.")
    p_html.add_argument("--output", required=True, help="Ruta al archivo de texto/html limpio.")
    p_html.set_defaults(func=cmd_limpiar_html)

    p_bgr = sub.add_parser("hex-a-bgr", help="Convierte #RRGGBB a &HAABBGGRR para libass.")
    p_bgr.add_argument("--hex", required=True, help="Color hex en formato #RRGGBB.")
    p_bgr.add_argument("--alpha", default="D9", help="Opacidad inversa en hex (00=opaco, D9~85%% fondo).")
    p_bgr.add_argument("--output", required=True, help="Ruta al archivo JSON de salida.")
    p_bgr.set_defaults(func=cmd_hex_a_bgr)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.func(args)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
