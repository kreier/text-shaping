#!/usr/bin/env python3
"""Inspect fonts in fonts/ for table format, unitsPerEm, GSUB/GPOS tags, and U+02B9."""

from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
FONTS_DIR = REPO_ROOT / "fonts"
TARGET_CODEPOINT = 0x02B9  # MODIFIER LETTER PRIME


def inspect_with_fonttools(font_path: Path) -> dict:
    from fontTools.ttLib import TTFont

    with TTFont(font_path, lazy=True) as font:
        fmt = "OTF/CFF" if "CFF " in font or "CFF2" in font else "TTF"
        upem = font["head"].unitsPerEm if "head" in font else None
        gsub_scripts = sorted(
            {r.ScriptTag for r in font["GSUB"].table.ScriptList.ScriptRecord}
            if "GSUB" in font and font["GSUB"].table.ScriptList
            else set()
        )
        gpos_scripts = sorted(
            {r.ScriptTag for r in font["GPOS"].table.ScriptList.ScriptRecord}
            if "GPOS" in font and font["GPOS"].table.ScriptList
            else set()
        )
        cmap = font.getBestCmap() or {}
        has_u02b9 = TARGET_CODEPOINT in cmap
    return {
        "format": fmt,
        "upem": upem,
        "gsub": gsub_scripts,
        "gpos": gpos_scripts,
        "has_u02b9": has_u02b9,
    }


def main() -> int:
    fonts = sorted(
        p for p in FONTS_DIR.iterdir() if p.suffix.lower() in {".ttf", ".otf"}
    )
    if not fonts:
        print(f"No font files found in {FONTS_DIR}")
        return 1

    try:
        import fontTools  # noqa: F401
    except ImportError:
        print(
            "fontTools is not installed. Run `pip install -r requirements.txt`.",
            file=sys.stderr,
        )
        return 1

    print("| Font | Format | unitsPerEm | GSUB scripts | GPOS scripts | U+02B9 |")
    print("| --- | --- | ---: | --- | --- | :---: |")
    for font_path in fonts:
        info = inspect_with_fonttools(font_path)
        gsub = ", ".join(info["gsub"]) or "-"
        gpos = ", ".join(info["gpos"]) or "-"
        prime = "yes" if info["has_u02b9"] else "no"
        print(
            f"| `{font_path.name}` | {info['format']} | {info['upem']} | {gsub} | {gpos} | {prime} |"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
