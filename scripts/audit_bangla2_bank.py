#!/usr/bin/env python3
"""Structural audit for SSC 2027 Bangla Second Paper question bank.

Checks question numbering/count, answer presence, chapter sequence and title uniqueness.
It does not certify linguistic correctness or model-answer quality.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "book" / "14-chapter-wise-question-bank.md"
MARKER = "## ২. বাংলা দ্বিতীয় পত্র — ব্যাকরণ ও নির্মিতি"
EXPECTED = [
    "ধ্বনি ও বর্ণ",
    "শব্দ, পদ ও শব্দগঠন",
    "সন্ধি",
    "সমাস",
    "কারক ও বিভক্তি",
    "বাক্য, বাচ্য ও উক্তি",
    "বানান, শুদ্ধ প্রয়োগ, বাগধারা ও শব্দার্থ",
    "নির্মিতি",
]
Q_RE = re.compile(r"^\*\*প্রশ্ন\s+([০-৯0-9]+)\.\s*(.*?)\*\*")
A_RE = re.compile(r"^\*\*উত্তর(?:\s|:)")

def to_ascii_digits(value):
    return value.translate(str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789"))

def main():
    text = BANK.read_text(encoding="utf-8")
    if MARKER not in text:
        print("ERROR: Bangla Second Paper section missing")
        return 1
    section = text.split(MARKER, 1)[1].split("\n## ", 1)[0]
    blocks = re.split(r"^### ", section, flags=re.M)[1:]
    errors = []
    print("SSC 2027 BANGLA SECOND PAPER STRUCTURAL AUDIT")
    print("Chapter | Questions | Answers | Unique titles | Result")
    for block in blocks:
        lines = block.splitlines()
        title = lines[0].strip()
        matches = [Q_RE.match(line) for line in lines if Q_RE.match(line)]
        numbers = [int(to_ascii_digits(m.group(1))) for m in matches]
        answers = sum(bool(A_RE.match(line)) for line in lines)
        titles = [re.sub(r"[\\W_]+", "", m.group(2).casefold(), flags=re.UNICODE) for m in matches]
        unique = len(set(titles))
        ok = len(matches) == 20 and numbers == list(range(1, 21)) and answers == 20 and unique == 20
        print(f"{title} | {len(matches)} | {answers} | {unique} | {'PASS' if ok else 'FAIL'}")
        if not ok:
            errors.append(title)
    names = [b.splitlines()[0].strip() for b in blocks]
    if names != EXPECTED:
        print("ERROR: chapter names/order mismatch")
        errors.append("chapter names/order")
    if len(blocks) != len(EXPECTED):
        print(f"ERROR: expected {len(EXPECTED)} chapters, found {len(blocks)}")
        errors.append("chapter count")
    if errors:
        print("AUDIT STATUS: FAIL — " + "; ".join(errors))
        return 1
    print("TOTAL: 8 sections, 160 questions, 160 answers, 160 unique question titles")
    print("AUDIT STATUS: PASS (structural checks only; editorial review remains separate)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
