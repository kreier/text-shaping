# Discoveries: Text Shaping Engines & Font Types

Notes collected while testing complex-script rendering (Khmer, Sinhala) and special punctuation (`U+02B9`) across `fpdf2`, `uharfbuzz`/HarfBuzz, and ReportLab.

## 1. How the `fpdf2` + HarfBuzz pipeline works

When `pdf.set_text_shaping(use_shaping_engine=True, ...)` is enabled:

1. `fpdf2` passes the character sequence to `uharfbuzz` (Python bindings for HarfBuzz).
2. HarfBuzz reads OpenType layout tables (`GSUB`/`GPOS`) from the font, combines character sequences into glyph clusters, and returns glyph IDs, `advanceWidth`, and `x_offset`/`y_offset` positions.
3. `fpdf2` uses the returned widths for `get_string_width()`, alignment, and line wrapping, then embeds the positioned glyphs into the PDF stream.

## 2. Why Noto Khmer differed from other Khmer Google Fonts

In June 2024, testing showed that `get_string_width()` and `pdf.get_x()` matched the rendered text with Khmer fonts created by Dan Hong (`Khmer-Regular.ttf`, `Battambang-Regular.ttf`, `Moul-Regular.ttf`, `Preahvihear-Regular.ttf`, `Siemreap-Regular.ttf`), while Noto Khmer fonts (`NotoSansKhmer-Regular.ttf`/`.otf`, `NotoSerifKhmer-Regular.ttf`, `NotoKhmer.ttf`) returned incorrect widths and broke right-alignment.

Inspecting `ឆ្នាំ` (`\u1786\u17D2\u1793\u17B6\u17C6`) with `uharfbuzz` on `NotoKhmer.ttf` (see [`reportlab/shaping.py`](../reportlab/shaping.py)) returned:

```text
uni178617B6   gid248=0   advanceWidth: 923   offset x:0    y:0
uni17D21793   gid209=0   advanceWidth: 0     offset x:-296 y:-26
uni17C6       gid137=0   advanceWidth: 0     offset x:47   y:-29
```

As explained by Simon Cozens in [notofonts/notofonts.github.io#46](https://github.com/notofonts/notofonts.github.io/issues/46), the difference comes from how fonts encode mark-attached glyphs (zero advance width plus `x_offset`/`y_offset` adjustments vs. pre-adjusted widths).

## 3. Resolution in `fpdf2`

PR `#1193` in `py-pdf/fpdf2` (discussed in [py-pdf/fpdf2#1187](https://github.com/py-pdf/fpdf2/issues/1187), merged June 2024, after `fpdf2` 2.7.9) resolved two issues:

1. **Automatic script detection** when enabling text shaping, so explicit `script` and `language` tags are no longer strictly required for Khmer.
2. **Text width calculation** for shaped clusters using mark-attached glyph advance widths.

Re-running [`khmer/stringwidth.py`](../khmer/stringwidth.py) after updating `fpdf2` fixed both the bounding boxes and right-alignment across all Noto and non-Noto Khmer fonts (both `.ttf` and `.otf`).

**Remaining caveat:** Copy/pasting shaped text from the generated PDF can still emit an extra or wrong character when HarfBuzz maps two glyphs to a single Unicode code point (the inverse of standard ligatures). Solving that in PDF requires `/ActualText` tagging.

## 4. ReportLab

At the time of testing (June–July 2024), ReportLab did not integrate a HarfBuzz-based shaping engine for Khmer (see the [reportlab-users thread](https://groups.google.com/g/reportlab-users/c/WHuatWlUUpE) and [kreier/timeline#35](https://github.com/kreier/timeline/issues/35)). Switching to `fpdf2` solved the rendering issue.

## 5. Sinhala

[`sinhala/stringwidth.py`](../sinhala/stringwidth.py) tests Sinhala strings (`අවුරුදු`, `බී.සී.ඊ.`) with `NotoSinhala.ttf` to compare unshaped vs. shaped output using OpenType tags `script="sinh"` and `language="sin"`.

## 6. Modifier letter prime (`U+02B9`)

In [`english/`](../english/README.md), `fpdf2` and ReportLab both drop `U+02B9` (`ʹ`) when the selected font does not contain a glyph for it, whereas Microsoft Word renders it using font fallback when exporting to PDF.

## References

- [py-pdf/fpdf2#1187](https://github.com/py-pdf/fpdf2/issues/1187) — Issue on Khmer Unicode Font Subscripts
- [notofonts/notofonts.github.io#46](https://github.com/notofonts/notofonts.github.io/issues/46) — Noto Khmer advance widths discussion
- [kreier/timeline#35](https://github.com/kreier/timeline/issues/35) — Khmer support and `uharfbuzz` test output
- [reportlab-users forum thread](https://groups.google.com/g/reportlab-users/c/WHuatWlUUpE) — ReportLab shaping discussion
- [OpenType Script Tags](https://learn.microsoft.com/en-us/typography/opentype/spec/scripttags) & [Language System Tags](https://learn.microsoft.com/en-us/typography/opentype/spec/languagetags)
