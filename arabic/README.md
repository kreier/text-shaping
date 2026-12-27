# text-shaping Arabic (RTL)

Tests rendering Arabic right-to-left strings and lam-alif ligatures (`مرحبا`, `سلام`, `العربية`, `لا`) using `fpdf2` and OpenType tags `script="arab"`, `language="ara"`, `direction="rtl"`.

Place `NotoSansArabic-Regular.ttf` in `fonts/` and run:

```sh
python3 arabic/stringwidth.py
```

Output is written to `output/`.
