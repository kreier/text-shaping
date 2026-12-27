# text-shaping Thai

Tests rendering Thai strings with tone marks and above/below vowels (`สวัสดี`, `น้ำ`, `ขอบคุณ`, `ผู้หญิง`) using `fpdf2` and OpenType tags `script="thai"`, `language="tha"`.

Place `NotoSansThai-Regular.ttf` in `fonts/` and run:

```sh
python3 thai/stringwidth.py
```

Output is written to `output/`.
