# text-shaping

![GitHub License](https://img.shields.io/github/license/kreier/text-shaping)
![GitHub Release](https://img.shields.io/github/v/release/kreier/text-shaping)

Test environment for rendering Asian fonts. Select the correct script tag of [173 scripts](https://learn.microsoft.com/en-us/typography/opentype/spec/scripttags) and then the correct language tag for one of the [634 possible languages](https://learn.microsoft.com/en-us/typography/opentype/spec/languagetags) used.

``` py
pdf.set_text_shaping(use_shaping_engine=True, script="khmr", language="khm")
```

## Setup

```sh
pip install -r requirements.txt
```

Scripts resolve paths relative to their own directory, so they can be run from either the repository root or their subdirectory.

## Khmer

With Noto fonts the returned width does not match with the actual font width after being processed by a font shaper like HarfBuzz. A result with `NotoSansKhmer-Regular` looks like this:

![Noto sans](docs/NotoSans.png)

The expected result is shown here with a Google font in Khmer regular:

![Google font](docs/GoogleFont.png)

## Sinhala

Tests rendering Sinhala text (`අවුරුදු`, `බී.සී.ඊ.`) with `NotoSinhala.ttf` and `fpdf2` using OpenType tags `script="sinh"` and `language="sin"`. See [sinhala/](sinhala/README.md).

## English

Tests rendering modifier letter prime (`U+02B9`) with `fpdf2` and compares against Microsoft Word output. See [english/](english/README.md).

## ReportLab / uharfbuzz

Inspects raw HarfBuzz glyph shaping output (`gid`, `cluster`, `advanceWidth`, offsets) for Khmer text using `uharfbuzz`. See [reportlab/shaping.py](reportlab/shaping.py).

## Additional Scripts

Test templates are included for additional complex scripts (they write PDFs to `output/` and skip gracefully if the listed font is not present in `fonts/`):

- **Thai** ([thai/](thai/README.md)): `script="thai"`, `language="tha"` (`NotoSansThai-Regular.ttf`)
- **Myanmar** ([myanmar/](myanmar/README.md)): `script="mymr"`, `language="mya"` (`NotoSansMyanmar-Regular.ttf`)
- **Devanagari** ([devanagari/](devanagari/README.md)): `script="deva"`, `language="hin"` (`NotoSansDevanagari-Regular.ttf`)
- **Arabic (RTL)** ([arabic/](arabic/README.md)): `script="arab"`, `language="ara"`, `direction="rtl"` (`NotoSansArabic-Regular.ttf`)

## Tools & Verification

- **Font metadata & table inspector:** `python3 scripts/inspect_fonts.py` prints format (`.ttf`/`.otf`), `unitsPerEm`, `GSUB`/`GPOS` script tags, and `U+02B9` coverage for every font in `fonts/`.
- **Engine comparison:** `python3 scripts/compare_engines.py` compares `uharfbuzz` glyph/advance widths against `fpdf2` (unshaped vs. shaped) and detects optional engines (`reportlab`, `weasyprint`).
- **Copy/paste extraction check:** `python3 scripts/verify_copy_paste.py khmer` checks generated Khmer PDFs with `pypdf` for the known `/ActualText` ligature extraction caveat (pass `--strict` to fail on mismatches).
- **`U+02B9` font fallback check:** `python3 english/check_u02b9_fallback.py` scans `fonts/` for `U+02B9` and demonstrates `fpdf2.set_fallback_fonts()` when a covering font is present.
- **CI workflow:** [.github/workflows/test.yml](.github/workflows/test.yml) runs syntax checks, font inspection, engine comparison, fallback checks, and copy/paste verification on Python 3.11–3.13, uploading any generated `output/` files as artifacts.

## Discoveries & References

A write-up of the findings across `fpdf2`, `uharfbuzz`/HarfBuzz, ReportLab, Noto vs. other Khmer fonts, and `U+02B9` is available in [docs/discoveries.md](docs/discoveries.md).

Key upstream threads referencing this repository:

- [py-pdf/fpdf2#1187](https://github.com/py-pdf/fpdf2/issues/1187) — Khmer Unicode subscripts & `get_string_width` bug (resolved in PR `#1193`)
- [notofonts/notofonts.github.io#46](https://github.com/notofonts/notofonts.github.io/issues/46) — Noto Khmer vs. Google Khmer fonts and mark-attached glyph advance widths
- [kreier/timeline#35](https://github.com/kreier/timeline/issues/35) — Khmer support & `uharfbuzz` glyph offset inspection
- [reportlab-users forum thread](https://groups.google.com/g/reportlab-users/c/WHuatWlUUpE) — HarfBuzz shaping status in ReportLab

## Fonts

See [fonts/README.md](fonts/README.md) for font licensing notes. The repository MIT license applies to the code and documentation, not to third-party font files.
