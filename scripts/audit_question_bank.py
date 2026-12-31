#!/usr/bin/env python3
"""Audit chapter-wise question coverage and decade-ledger completeness."""
from pathlib import Path
import csv
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "book" / "14-chapter-wise-question-bank.md"
LEDGER = ROOT / "data" / "question-ledger.csv"

QUESTION_RE = re.compile(r"^(?:\*\*(?:প্রশ্ন|Question)\s+[০-৯0-9]+[.)]|[0-9০-৯]+[.)]\s+)")

def audit_bank():
    text = BANK.read_text(encoding="utf-8")
    subject = "(unassigned)"
    chapter = None
    counts = []
    n = 0
    for line in text.splitlines():
        if line.startswith("## "):
            if chapter is not None:
                counts.append((subject, chapter, n))
            subject = line[3:].strip()
            chapter = None
        elif line.startswith("### "):
            if chapter is not None:
                counts.append((subject, chapter, n))
            chapter = line[4:].strip()
            n = 0
        elif chapter is not None and QUESTION_RE.match(line.strip()):
            n += 1
    if chapter is not None:
        counts.append((subject, chapter, n))
    return counts

def audit_ledger():
    with LEDGER.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    fields = ("canonical_question_id", "duplicate_group_id")
    missing = {field: sum(not row.get(field, "").strip() for row in rows) for field in fields}
    pending_answers = sum(row.get("answer_verified", "").strip().lower() != "yes" for row in rows)
    pending_syllabus = sum(row.get("syllabus_2027_match", "").strip().lower() not in ("yes", "confirmed") for row in rows)
    return rows, missing, pending_answers, pending_syllabus

def main():
    counts = audit_bank()
    rows, missing, pending_answers, pending_syllabus = audit_ledger()
    print("CHAPTER QUESTION COVERAGE (target: exactly 20 per chapter)")
    for subject, chapter, count in counts:
        state = "OK" if count == 20 else ("SHORT" if count < 20 else "OVER")
        print(f"{state:5} | {count:2}/20 | {subject} | {chapter}")
    short = sum(count < 20 for _, _, count in counts)
    over = sum(count > 20 for _, _, count in counts)
    print("\nDECADE LEDGER")
    print(f"Occurrences recorded: {len(rows)}")
    print(f"Missing canonical IDs: {missing['canonical_question_id']}")
    print(f"Missing duplicate-group IDs: {missing['duplicate_group_id']}")
    print(f"Answers not verified: {pending_answers}")
    print(f"2027 syllabus mapping not confirmed: {pending_syllabus}")
    print(f"Chapters below 20 questions: {short}/{len(counts)}")
    print(f"Chapters above 20 questions (review numbering/scope): {over}/{len(counts)}")
    if short or over or any(missing.values()) or pending_answers or pending_syllabus:
        print("\nAUDIT STATUS: INCOMPLETE — do not label the book as final.")
        return 1
    print("\nAUDIT STATUS: PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
