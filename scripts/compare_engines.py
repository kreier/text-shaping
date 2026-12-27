#!/usr/bin/env python3
"""Compare shaping width/glyph output across available engines for Khmer."""

from pathlib import Path
import importlib.util

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_FONT = REPO_ROOT / "fonts" / "NotoSansKhmer-Regular.ttf"
SAMPLE_TEXT = "\u1786\u17D2\u1793\u17B6\u17C6"  # ឆ្នាំ (years)
FONT_SIZE_PT = 24


def measure_uharfbuzz(font_path: Path, text: str) -> str:
    import uharfbuzz as hb

    blob = hb.Blob.from_file_path(str(font_path))
    face = hb.Face(blob)
    font = hb.Font(face)
    upem = face.upem

    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})

    total_advance = sum(pos.x_advance for pos in buf.glyph_positions)
    width_pt = total_advance * FONT_SIZE_PT / upem
    return f"{len(buf.glyph_infos)} glyphs, {total_advance}/{upem} em ({width_pt:.2f} pt)"


def measure_fpdf2(font_path: Path, text: str, shaping: bool) -> str:
    from fpdf import FPDF

    pdf = FPDF(unit="pt")
    pdf.add_page()
    pdf.add_font("testfont", fname=str(font_path))
    pdf.set_font("testfont", size=FONT_SIZE_PT)
    if shaping:
        pdf.set_text_shaping(use_shaping_engine=True, script="khmr", language="khm")
    width_pt = pdf.get_string_width(text)
    return f"{width_pt:.2f} pt"


def check_optional_engine(module_name: str, label: str) -> str:
    if importlib.util.find_spec(module_name) is None:
        return "not installed"
    return f"installed ({label} available)"


def main() -> int:
    print(f"Font: `{DEFAULT_FONT.name}` | Text: `{SAMPLE_TEXT}` ({len(SAMPLE_TEXT)} code points) | Size: {FONT_SIZE_PT} pt\n")
    print("| Engine | Result |")
    print("| --- | --- |")

    if importlib.util.find_spec("uharfbuzz") is not None:
        print(f"| `uharfbuzz` | {measure_uharfbuzz(DEFAULT_FONT, SAMPLE_TEXT)} |")
    else:
        print("| `uharfbuzz` | not installed |")

    if importlib.util.find_spec("fpdf") is not None:
        print(f"| `fpdf2` (unshaped) | {measure_fpdf2(DEFAULT_FONT, SAMPLE_TEXT, False)} |")
        print(f"| `fpdf2` (shaped) | {measure_fpdf2(DEFAULT_FONT, SAMPLE_TEXT, True)} |")
    else:
        print("| `fpdf2` | not installed |")

    print(f"| `reportlab` | {check_optional_engine('reportlab', 'no built-in HarfBuzz')} |")
    print(f"| `weasyprint` | {check_optional_engine('weasyprint', 'Pango/HarfBuzz')} |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
