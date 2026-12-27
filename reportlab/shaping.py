#!/usr/bin/env python3
from pathlib import Path

import uharfbuzz as hb

FONTS_DIR = Path(__file__).resolve().parent.parent / "fonts"
fontfile = str(FONTS_DIR / "NotoKhmer.ttf")

# U+1786 Khmer Letter Cha
# U+17D2 Khmer Sign Coeng
# U+1793 Khmer Letter No
# U+17B6 Khmer Vowel Sign Aa
# U+17C6 Khmer Sign Nikahit
text = "\u1786\u17D2\u1793\u17B6\u17C6"

blob = hb.Blob.from_file_path(fontfile)
face = hb.Face(blob)
font = hb.Font(face)

buf = hb.Buffer()
buf.add_str(text)
buf.guess_segment_properties()

features = {"kern": True, "liga": True}
hb.shape(font, buf, features)

infos = buf.glyph_infos
positions = buf.glyph_positions

for info, pos in zip(infos, positions):
    gid = info.codepoint
    glyph_name = font.glyph_to_string(gid)
    cluster = info.cluster
    x_advance = pos.x_advance
    x_offset = pos.x_offset
    y_offset = pos.y_offset
    # print(f"{glyph_name} gid{gid}={cluster}@{x_advance},{y_offset}+{x_advance}")
    print(f"{glyph_name} \t gid{gid}={cluster} \t advanceWidth: {x_advance} \t offset x:{x_offset} y:{y_offset}")
