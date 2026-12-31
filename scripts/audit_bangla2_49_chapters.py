#!/usr/bin/env python3
"""Audit MCQ coverage (chapters 1–43) and written coverage (chapters 44–49)."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "book" / "15-bangla2-chapter-wise.md"
Q_RE = re.compile(r"^\*\*প্রশ্ন\s+([০-৯0-9]+)\.\s*(.*?)\*\*")
A_RE = re.compile(r"^\*\*উত্তর:(.*)$")
OPTION_RE = re.compile(r"^\(ক\).+\(খ\).+\(গ\).+\(ঘ\)", re.M)

def digits(value):
    return value.translate(str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789"))

def has_answer(lines, index):
    inline = A_RE.match(lines[index]).group(1).replace("**", "").strip()
    if inline:
        return True
    for line in lines[index + 1:]:
        value = line.strip()
        if not value:
            continue
        if value.startswith("**প্রশ্ন ") or value.startswith("## পরিচ্ছেদ "):
            return False
        return True
    return False

def main():
    text = BANK.read_text(encoding="utf-8")
    blocks = re.split(r"^## পরিচ্ছেদ\s+", text, flags=re.M)[1:]
    errors = []
    mcq_total = written_total = 0
    print("CHAPTER | TYPE | QUESTIONS | ANSWERS | OPTIONS | UNIQUE | RESULT")
    for block in blocks:
        lines = block.splitlines()
        heading = lines[0].strip()
        match_heading = re.match(r"([০-৯0-9]+):", heading)
        if not match_heading:
            errors.append(f"Invalid chapter heading: {heading}")
            continue
        number = int(digits(match_heading.group(1)))
        expected_type = "MCQ" if number <= 43 else "WRITTEN"
        q_matches = [Q_RE.match(line) for line in lines if Q_RE.match(line)]
        nums = [int(digits(m.group(1))) for m in q_matches]
        prompts = [re.sub(r"\s+", " ", m.group(2)).strip() for m in q_matches]
        answer_indexes = [i for i, line in enumerate(lines) if A_RE.match(line)]
        answers_ok = len(answer_indexes) == 20 and all(has_answer(lines, i) for i in answer_indexes)
        unique_ok = len(prompts) == len(set(prompts)) and all(prompts)
        options = len(OPTION_RE.findall("\n".join(lines)))
        if expected_type == "MCQ":
            type_ok = options == 20
            if type_ok:
                mcq_total += len(q_matches)
        else:
            type_ok = options == 0
            if type_ok:
                written_total += len(q_matches)
        valid = len(q_matches) == 20 and nums == list(range(1, 21)) and answers_ok and unique_ok and type_ok
        print(f"{heading} | {expected_type} | {len(q_matches)} | {answers_ok} | {options} | {unique_ok} | {'PASS' if valid else 'FAIL'}")
        if not valid:
            errors.append(f"{heading}: count={len(q_matches)}, answers={answers_ok}, options={options}, unique={unique_ok}")
    if len(blocks) != 49:
        errors.append(f"Expected 49 chapters, found {len(blocks)}")
    if errors:
        print("AUDIT: FAIL")
        for item in errors:
            print(" - " + item)
        return 1
    print(f"AUDIT: PASS — {mcq_total} MCQs (chapters 1–43) + {written_total} written questions (chapters 44–49).")
    print("This is a structural check only; subject accuracy, syllabus fit and answer quality require editorial review.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
