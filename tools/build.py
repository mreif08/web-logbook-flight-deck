#!/usr/bin/env python3
"""Build theme/custom.css from src/flight-deck.css and embed the fonts.

Usage (from the repository root):  python3 tools/build.py
"""
import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "flight-deck.css"
OUT = ROOT / "theme" / "custom.css"
FONTS = ROOT / "fonts"

# (family, weight, format, file)
FACES = [
    ("Manrope Variable", "200 800", "woff2-variations", "manrope-latin-wght-normal.woff2"),
    ("B612 Mono", "400", "woff2", "b612-mono-latin-400-normal.woff2"),
    ("B612 Mono", "700", "woff2", "b612-mono-latin-700-normal.woff2"),
]

# Latin subset (covers German umlauts and other Western European characters)
UNICODE_RANGE = (
    "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,"
    "U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
)


def main() -> None:
    parts = [
        SRC.read_text(encoding="utf-8").rstrip(),
        "",
        "/* ==========================================================================",
        "   Embedded fonts — SIL Open Font License 1.1 (see fonts/OFL-*.txt)",
        "   Manrope © The Manrope Project Authors · B612 Mono © The B612 Project Authors",
        "   ========================================================================== */",
    ]
    for family, weight, fmt, filename in FACES:
        data = base64.b64encode((FONTS / filename).read_bytes()).decode("ascii")
        parts.append(
            f"@font-face {{ font-family: '{family}'; font-style: normal; font-weight: {weight}; "
            f"font-display: swap; unicode-range: {UNICODE_RANGE}; "
            f"src: url(data:font/woff2;base64,{data}) format('{fmt}'); }}"
        )
    OUT.write_text("\n".join(parts) + "\n", encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
