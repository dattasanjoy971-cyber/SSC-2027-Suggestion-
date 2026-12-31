#!/usr/bin/env python3
"""Structural audit for the NCTB 49-chapter Bangla Second Paper bank."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "book" / "15-bangla2-chapter-wise.md"
Q_RE = re.compile(r"^\*\*প্রশ্ন\s+([০-৯0-9]+)\.\s*(.*?)\*\*")
A_RE = re.compile(r"^\*\*উত্তর:\s*(.+)$")

def digits(value):
    return value.translate(str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789"))

def main():
    text = BANK.read_text(encoding="utf-8")
    blocks = re.split(r"^## পরিচ্ছেদ\s+", text, flags=re.M)[1:]
    errors = []
    completed = 0
    print("NCTB BANGLA SECOND PAPER — 49-CHAPTER STRUCTURAL AUDIT")
    print("Chapter | Questions | Answers | Unique prompts | Non-empty answers | Result")
    for block in blocks:
        lines = block.splitlines()
        heading = lines[0].strip()
        matches = [Q_RE.match(line) for line in lines if Q_RE.match(line)]
        nums = [int(digits(m.group(1))) for m in matches]
        prompts = [re.sub(r"\s+", " ", m.group(2)).strip() for m in matches]
        answer_matches = [A_RE.match(line) for line in lines if A_RE.match(line)]
        answers = len(answer_matches)
        unique_prompts = len(prompts) == len(set(prompts)) and all(prompts)
        nonempty_answers = answers == 20 and all(m.group(1).strip() for m in answer_matches)
        valid = (
            len(matches) == 20
            and nums == list(range(1, 21))
            and answers == 20
            and unique_prompts
            and nonempty_answers
        )
        if valid:
            status = "PASS"
            completed += 1
        else:
            status = "FAIL"
            errors.append(
                f"{heading}: questions={len(matches)}, answers={answers}, "
                f"unique_prompts={unique_prompts}, nonempty_answers={nonempty_answers}"
            )
        print(f"{heading} | {len(matches)} | {answers} | {unique_prompts} | {nonempty_answers} | {status}")
    if len(blocks) != 49:
        errors.append(f"expected 49 chapter sections, found {len(blocks)}")
    if errors:
        print("AUDIT STATUS: FAIL")
        for error in errors:
            print(" - " + error)
        return 1
    print(f"STRUCTURAL STATUS: PASS — {completed}/49 chapters, {completed*20} prompts and {completed*20} non-empty answer markers.")
    print("LIMITATION: this audit does not establish grammatical correctness, factual accuracy, syllabus alignment, or answer quality.")
    print("SUBJECT STATUS: DRAFTED; editorial and independent teacher review remain required.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
