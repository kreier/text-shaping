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

## Discoveries & References

A write-up of the findings across `fpdf2`, `uharfbuzz`/HarfBuzz, ReportLab, Noto vs. other Khmer fonts, and `U+02B9` is available in [docs/discoveries.md](docs/discoveries.md).

Key upstream threads referencing this repository:

- [py-pdf/fpdf2#1187](https://github.com/py-pdf/fpdf2/issues/1187) — Khmer Unicode subscripts & `get_string_width` bug (resolved in PR `#1193`)
- [notofonts/notofonts.github.io#46](https://github.com/notofonts/notofonts.github.io/issues/46) — Noto Khmer vs. Google Khmer fonts and mark-attached glyph advance widths
- [kreier/timeline#35](https://github.com/kreier/timeline/issues/35) — Khmer support & `uharfbuzz` glyph offset inspection
- [reportlab-users forum thread](https://groups.google.com/g/reportlab-users/c/WHuatWlUUpE) — HarfBuzz shaping status in ReportLab

## Fonts

See [fonts/README.md](fonts/README.md) for font licensing notes. The repository MIT license applies to the code and documentation, not to third-party font files.
