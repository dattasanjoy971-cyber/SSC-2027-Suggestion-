#!/usr/bin/env python3
"""Audit 20 MCQs in all 49 chapters plus 20 written tasks in chapters 44–49."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "book" / "15-bangla2-chapter-wise.md"
Q_RE = re.compile(r"^\*\*প্রশ্ন\s+([০-৯0-9]+)\.\s*(.*?)\*\*")
MCQ_RE = re.compile(r"^\*\*MCQ\s+([০-৯0-9]+)\.\s*(.*?)\*\*")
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
        if value.startswith("**প্রশ্ন ") or value.startswith("**MCQ ") or value.startswith("## পরিচ্ছেদ "):
            return False
        return True
    return False

def main():
    text = BANK.read_text(encoding="utf-8")
    blocks = re.split(r"^## পরিচ্ছেদ\s+", text, flags=re.M)[1:]
    errors = []
    mcq_total = written_total = 0
    print("CHAPTER | MCQ | WRITTEN | ANSWERS | OPTIONS | RESULT")
    for block in blocks:
        lines = block.splitlines()
        heading = lines[0].strip()
        match_heading = re.match(r"([০-৯0-9]+):", heading)
        if not match_heading:
            errors.append(f"Invalid chapter heading: {heading}")
            continue
        number = int(digits(match_heading.group(1)))
        base_matches = [Q_RE.match(line) for line in lines if Q_RE.match(line)]
        extra_mcq_matches = [MCQ_RE.match(line) for line in lines if MCQ_RE.match(line)]
        base_nums = [int(digits(m.group(1))) for m in base_matches]
        extra_nums = [int(digits(m.group(1))) for m in extra_mcq_matches]
        base_titles = [re.sub(r"\s+", " ", m.group(2)).strip() for m in base_matches]
        extra_titles = [re.sub(r"\s+", " ", m.group(2)).strip() for m in extra_mcq_matches]
        answer_indexes = [i for i, line in enumerate(lines) if A_RE.match(line)]
        expected_written = 20 if number >= 44 else 0
        expected_answers = 20 + expected_written
        answers_ok = len(answer_indexes) == expected_answers and all(has_answer(lines, i) for i in answer_indexes)
        unique_ok = (
            len(base_titles) == len(set(base_titles))
            and len(extra_titles) == len(set(extra_titles))
            and all(base_titles)
            and all(extra_titles)
        )
        options = len(OPTION_RE.findall("\n".join(lines)))
        base_mcq_ok = len(base_matches) == 20 and base_nums == list(range(1, 21))
        extra_mcq_ok = (
            len(extra_mcq_matches) == 20 and extra_nums == list(range(1, 21))
            if number >= 44 else len(extra_mcq_matches) == 0
        )
        written_ok = len(base_matches) == 20 if number >= 44 else len(base_matches) == 20
        valid = base_mcq_ok and extra_mcq_ok and written_ok and answers_ok and unique_ok and options == 20
        if valid:
            mcq_total += 20 + (20 if number >= 44 else 0)
            written_total += expected_written
        else:
            errors.append(
                f"{heading}: base_questions={len(base_matches)}, extra_mcq={len(extra_mcq_matches)}, "
                f"answers={len(answer_indexes)}, options={options}, unique={unique_ok}"
            )
        print(f"{heading} | {20 + (20 if number >= 44 else 0) if valid else 'FAIL'} | {expected_written if valid else 'FAIL'} | {answers_ok} | {options} | {'PASS' if valid else 'FAIL'}")
    if len(blocks) != 49:
        errors.append(f"Expected 49 chapters, found {len(blocks)}")
    if errors:
        print("AUDIT: FAIL")
        for item in errors:
            print(" - " + item)
        return 1
    print(f"AUDIT: PASS — {mcq_total} MCQs across all 49 chapters + {written_total} written tasks across six composition chapters.")
    print("This is a structural check only; subject accuracy, syllabus fit and answer quality require editorial review.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
