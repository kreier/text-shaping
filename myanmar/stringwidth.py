from pathlib import Path

from fpdf import FPDF

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
FONTS_DIR = REPO_ROOT / "fonts"
OUTPUT_DIR = REPO_ROOT / "output"

FONT_FILES = ["NotoSansMyanmar-Regular.ttf"]
# Strings: hello, Myanmar, thank you, vowel reordering example
TEST_STRINGS = ["မင်္ဂလာပါ", "မြန်မာ", "ကျေးဇူးတင်ပါတယ်", "ကောင်း"]


def render_strings(pdf: FPDF, strings: list[str]) -> None:
    pdf.set_font("testfont", size=24)
    pdf.set_draw_color(160)
    pdf.set_line_width(0.3)
    for string in strings:
        pdf.rect(pdf.get_x(), pdf.get_y() + 2, pdf.get_string_width(string), 13, style="D")
        pdf.cell(h=17, text=string + " ")
    pdf.ln()


def info(pdf: FPDF, text: str) -> None:
    pdf.set_font("Helvetica", size=12)
    pdf.cell(text=text)
    pdf.ln()


def main() -> int:
    available = [f for f in FONT_FILES if (FONTS_DIR / f).exists()]
    if not available:
        print(f"Skipping Myanmar test: place one of {FONT_FILES} in {FONTS_DIR}.")
        return 0

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for typeface in available:
        pdf = FPDF(orientation="P", unit="mm", format="A4")
        pdf.add_page()
        pdf.c_margin = 0
        pdf.add_font("testfont", style="", fname=str(FONTS_DIR / typeface))
        info(pdf, "Rendering without shape engine:")
        render_strings(pdf, TEST_STRINGS)
        info(pdf, "Now activating the shape engine (mymr / mya):")
        pdf.set_text_shaping(use_shaping_engine=True, script="mymr", language="mya")
        render_strings(pdf, TEST_STRINGS)
        render_strings(pdf, ["".join(TEST_STRINGS)])
        out = OUTPUT_DIR / f"fpdf2_stringwidth_myanmar_{typeface}.pdf"
        pdf.output(str(out))
        print(f"Wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
