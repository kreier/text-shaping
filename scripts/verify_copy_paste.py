#!/usr/bin/env python3
"""Verify copy/paste text extraction from generated Khmer PDFs using pypdf."""

import argparse
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
EXPECTED_STRINGS = [
    "ឆ្នាំ",
    "ម្នាក់ ឯង",
    "ឆ្នាំទី១",
    "ដង្កាវ",
    "ង្គ្រា",
]


def to_codepoints(text: str) -> str:
    return " ".join(f"U+{ord(ch):04X}" for ch in text)


def check_pdf(pdf_path: Path) -> tuple[bool, str]:
    from pypdf import PdfReader

    reader = PdfReader(str(pdf_path))
    extracted = "\n".join(page.extract_text() or "" for page in reader.pages)
    missing = [s for s in EXPECTED_STRINGS if s not in extracted]
    if not missing:
        return True, "all expected strings found"
    return False, f"missing: {', '.join(missing)}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "pdf_dir",
        nargs="?",
        default=str(REPO_ROOT / "khmer"),
        help="Directory containing generated Khmer PDF files (default: khmer/)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero if any PDF fails exact string extraction",
    )
    args = parser.parse_args()

    try:
        import pypdf  # noqa: F401
    except ImportError:
        print(
            "pypdf is not installed. Run `pip install -r requirements.txt`.",
            file=sys.stderr,
        )
        return 1

    pdf_dir = Path(args.pdf_dir)
    pdfs = sorted(pdf_dir.glob("*.pdf"))
    if not pdfs:
        print(f"No PDF files found in {pdf_dir}")
        return 1

    print("| PDF | Copy/Paste Status | Details |")
    print("| --- | :---: | --- |")
    failures = 0
    for pdf_path in pdfs:
        ok, details = check_pdf(pdf_path)
        status = "PASS" if ok else "WARN"
        if not ok:
            failures += 1
        print(f"| `{pdf_path.name}` | {status} | {details} |")

    print(f"\nChecked {len(pdfs)} PDFs ({len(pdfs) - failures} passed, {failures} with known/potential mismatch).")
    if args.strict and failures:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
