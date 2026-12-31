#!/usr/bin/env python3
"""Progress audit for the NCTB 49-chapter Bangla Second Paper bank.

The full 49-chapter project is being populated incrementally. This script
requires every chapter already started to have exactly 20 numbered questions
and 20 answer markers, then reports how many of the 49 are still pending.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "book" / "15-bangla2-chapter-wise.md"
Q_RE = re.compile(r"^\*\*প্রশ্ন\s+([০-৯0-9]+)\.\s*(.*?)\*\*")
A_RE = re.compile(r"^\*\*উত্তর:")

def digits(value):
    return value.translate(str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789"))

def main():
    text = BANK.read_text(encoding="utf-8")
    blocks = re.split(r"^## পরিচ্ছেদ\s+", text, flags=re.M)[1:]
    errors = []
    completed = 0
    print("NCTB BANGLA SECOND PAPER — 49-CHAPTER PROGRESS AUDIT")
    print("Chapter | Questions | Answers | Result")
    for block in blocks:
        lines = block.splitlines()
        heading = lines[0].strip()
        matches = [Q_RE.match(line) for line in lines if Q_RE.match(line)]
        nums = [int(digits(m.group(1))) for m in matches]
        answers = sum(bool(A_RE.match(line)) for line in lines)
        if len(matches) == 20 and nums == list(range(1, 21)) and answers == 20:
            status = "PASS"
            completed += 1
        else:
            status = "FAIL"
            errors.append(heading)
        print(f"{heading} | {len(matches)} | {answers} | {status}")
    if errors:
        print("AUDIT STATUS: FAIL — started chapters must each contain 20 sequential questions and 20 answers.")
        return 1
    pending = 49 - completed
    print(f"CURRENTLY COMPLETE: {completed}/49 chapters ({completed*20} questions, {completed*20} answers)")
    print(f"REMAINING: {pending}/49 chapters ({pending*20} questions and answers still required)")
    print("PROGRESS AUDIT: PASS — all chapters started so far have complete 20-question sets.")
    print("FULL SUBJECT STATUS: INCOMPLETE until all 49 chapters are completed and reviewed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
