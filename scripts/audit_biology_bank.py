#!/usr/bin/env python3
"""Focused structural audit for the SSC 2027 Biology model-question bank.

This validates counts, numbering, answer presence and repeated question titles.
It does not claim to prove scientific correctness; that requires editorial review.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "book" / "14-chapter-wise-question-bank.md"
EXPECTED = [
    "জীবন পাঠ", "জীবকোষ ও টিস্যু", "কোষ বিভাজন", "জীবনীশক্তি",
    "খাদ্য, পুষ্টি ও পরিপাক", "জীবে পরিবহণ", "গ্যাসীয় বিনিময়",
    "রেচন প্রক্রিয়া", "দৃঢ়তা প্রদান ও চলন", "সমন্বয়",
    "জীবের প্রজনন", "জীবের বংশগতি ও জৈব অভিব্যক্তি",
    "জীবের পরিবেশ", "জীবপ্রযুক্তি",
]
Q_RE = re.compile(r"^\*\*প্রশ্ন\s+([০-৯0-9]+)\.\s*(.*?)\*\*\s*$")
A_RE = re.compile(r"^\*\*উত্তর:\*\*")

def main():
    text = BANK.read_text(encoding="utf-8")
    marker = "## ৮. জীববিজ্ঞান — অধ্যায়ভিত্তিক প্রশ্ন"
    if marker not in text:
        print("ERROR: Biology section marker missing")
        return 1
    bio = text.split(marker, 1)[1]
    next_subject = re.search(r"^## ", bio, re.M)
    if next_subject:
        bio = bio[:next_subject.start()]

    sections = re.split(r"^### ", bio, flags=re.M)[1:]
    errors = []
    print("SSC 2027 BIOLOGY QUESTION BANK AUDIT")
    print("Chapter | Questions | Answers | Unique titles | Result")
    for section in sections:
        lines = section.splitlines()
        title = lines[0].strip()
        qmatches = [(i, Q_RE.match(line)) for i, line in enumerate(lines) if Q_RE.match(line)]
        qnums = [int(m.group(1).translate(str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789"))) for _, m in qmatches]
        answers = sum(bool(A_RE.match(line)) for line in lines)
        titles = [m.group(2).strip().casefold() for _, m in qmatches]
        unique = len(set(re.sub(r"[\W_]+", "", t, flags=re.UNICODE) for t in titles))
        ok = len(qmatches) == 20 and answers == 20 and qnums == list(range(1, 21)) and unique == 20
        print(f"{title} | {len(qmatches)} | {answers} | {unique} | {'PASS' if ok else 'FAIL'}")
        if not ok:
            errors.append(title)

    names = [s.splitlines()[0].strip() for s in sections]
    if names != EXPECTED:
        errors.append("chapter order/name mismatch")
        print("ERROR: chapter names/order do not match the expected 14-chapter sequence")
    if len(sections) != 14:
        errors.append("chapter count mismatch")
        print(f"ERROR: expected 14 chapters, found {len(sections)}")

    if errors:
        print("AUDIT STATUS: FAIL — " + "; ".join(errors))
        return 1
    print("TOTAL: 14 chapters, 280 questions, 280 answers, 280 unique question titles")
    print("AUDIT STATUS: PASS (structural checks only; not a scientific peer review)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
