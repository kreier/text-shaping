# text-shaping Myanmar

Tests rendering Myanmar/Burmese strings with stacked consonants and vowel reordering (`မင်္ဂလာပါ`, `မြန်မာ`, `ကျေးဇူးတင်ပါတယ်`, `ကောင်း`) using `fpdf2` and OpenType tags `script="mymr"`, `language="mya"`.

Place `NotoSansMyanmar-Regular.ttf` in `fonts/` and run:

```sh
python3 myanmar/stringwidth.py
```

Output is written to `output/`.
