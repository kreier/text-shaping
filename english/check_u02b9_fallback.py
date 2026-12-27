#!/usr/bin/env python3
"""Check which fonts in fonts/ support U+02B9 and test fpdf2 font fallback."""

from pathlib import Path
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
FONTS_DIR = REPO_ROOT / "fonts"
OUTPUT_DIR = REPO_ROOT / "output"
TARGET_CODEPOINT = 0x02B9  # MODIFIER LETTER PRIME
TEST_STRINGS = ["Me·thuʹse·lah", "Ma·halʹa·lel", "Laʹmech", "Eʹnosh"]


def find_fonts_with_codepoint(codepoint: int) -> list[Path]:
    from fontTools.ttLib import TTFont

    matches: list[Path] = []
    for font_path in sorted(FONTS_DIR.iterdir()):
        if font_path.suffix.lower() not in {".ttf", ".otf"}:
            continue
        with TTFont(font_path, lazy=True) as font:
            cmap = font.getBestCmap() or {}
            if codepoint in cmap:
                matches.append(font_path)
    return matches


def main() -> int:
    try:
        import fontTools  # noqa: F401
    except ImportError:
        print(
            "fontTools is not installed. Run `pip install -r requirements.txt`.",
            file=sys.stderr,
        )
        return 1

    matches = find_fonts_with_codepoint(TARGET_CODEPOINT)
    if matches:
        print(f"Fonts in fonts/ containing U+{TARGET_CODEPOINT:04X}:")
        for font_path in matches:
            print(f"  - {font_path.name}")
    else:
        print(
            f"None of the fonts currently in {FONTS_DIR} contain U+{TARGET_CODEPOINT:04X} "
            "(MODIFIER LETTER PRIME). Add a fallback font with coverage (e.g. DejaVu Sans or Noto Sans) "
            "to render it with fpdf2.set_fallback_fonts()."
        )
        return 0

    try:
        from fpdf import FPDF
    except ImportError:
        print("fpdf2 is not installed; skipping fallback PDF generation.")
        return 0

    base_font = FONTS_DIR / "Roboto-Regular.ttf"
    fallback_font = matches[0]
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    pdf = FPDF(unit="mm", format="A4")
    pdf.add_page()
    pdf.add_font("base", fname=str(base_font))
    pdf.add_font("fallback", fname=str(fallback_font))
    pdf.set_font("base", size=18)
    pdf.set_fallback_fonts(["fallback"])
    for text in TEST_STRINGS:
        pdf.cell(h=10, text=text, new_x="LMARGIN", new_y="NEXT")

    out_path = OUTPUT_DIR / "u02b9_fallback.pdf"
    pdf.output(str(out_path))
    print(f"Generated fallback test PDF: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
