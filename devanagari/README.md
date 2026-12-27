# text-shaping Devanagari

Tests rendering Devanagari strings with conjuncts and matras (`नमस्ते`, `भारत`, `हिंदी`, `प्रक्रिया`) using `fpdf2` and OpenType tags `script="deva"`, `language="hin"`.

Place `NotoSansDevanagari-Regular.ttf` in `fonts/` and run:

```sh
python3 devanagari/stringwidth.py
```

Output is written to `output/`.
