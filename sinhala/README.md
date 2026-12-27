# text-shaping Sinhala

Tests rendering Sinhala strings (`අවුරුදු`, `බී.සී.ඊ.`) with `fpdf2` and `NotoSinhala.ttf`, comparing output with and without the shaping engine enabled.

```python
pdf.set_text_shaping(use_shaping_engine=True, script="sinh", language="sin")
```

Run:

```sh
python3 sinhala/stringwidth.py
```
