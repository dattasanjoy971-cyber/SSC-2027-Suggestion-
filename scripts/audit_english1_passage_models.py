#!/usr/bin/env python3
"""Structural audit for the English First Paper Seen/Unseen passage bank."""
from pathlib import Path
import re
import sys

path = Path(__file__).resolve().parents[1] / "book" / "16-english1-passage-models.md"
text = path.read_text(encoding="utf-8")
seen = re.findall(r"^### A\. Seen Passage Model (\d{2})", text, re.M)
unseen = re.findall(r"^### B\. Unseen Passage Model (\d{2})", text, re.M)
errors = []
expected = [f"{n:02d}" for n in range(1, 21)]
if len(seen) != len(set(seen)) or seen != expected[:len(seen)]:
    errors.append(f"Seen model numbering must be unique and sequential from 01; found {seen}")
if len(unseen) != len(set(unseen)) or unseen != expected[:len(unseen)]:
    errors.append(f"Unseen model numbering must be unique and sequential from 01; found {unseen}")
if len(seen) != len(unseen):
    errors.append(f"Seen/Unseen pair counts differ: {len(seen)} vs {len(unseen)}")
if len(seen) > 20 or len(unseen) > 20:
    errors.append("More than 20 models found in one bank")
for n in seen:
    start = text.find(f"### A. Seen Passage Model {n}")
    end = text.find("### B. Unseen Passage Model", start)
    block = text[start:end if end >= 0 else len(text)]
    for phrase in ("Choose the correct answer. (1×7=7)", "Answer the following questions. (2×5=10)", "Fill in the gaps with suitable words. (1×5=5)", "**Answer key:**", "**Model answers**"):
        if phrase not in block:
            errors.append(f"Seen Model {n}: missing {phrase}")
for n in unseen:
    start = text.find(f"### B. Unseen Passage Model {n}")
    end = text.find("## Model Pair", start + 10)
    block = text[start:end if end >= 0 else len(text)]
    checks = [
        (r"Complete (?:the table with information from the passage|the information table|the information transfer table)\. \(1×5=5\)", "information-transfer table"),
        (r"Write a summary(?: of the passage)?\. \(10\)", "summary task"),
        (r"Match the parts in columns A, B and C", "matching task"),
        (r"Rearrange the following sentences in the correct order\. \(1×8=8\)", "rearranging task"),
        (r"\*\*Answers:\*\*", "answer key"),
        (r"\*\*Model summary:\*\*", "model summary"),
        (r"\*\*Correct order:\*\*", "rearranging answer"),
    ]
    for pattern, label in checks:
        if not re.search(pattern, block):
            errors.append(f"Unseen Model {n}: missing {label}")
if errors:
    print("English First Paper passage-model audit FAILED:")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print(f"English First Paper passage-model audit PASSED: {len(seen)} Seen + {len(unseen)} Unseen models structurally present.")
print("Target remains 20 Seen + 20 Unseen. This audit checks structure only, not source accuracy or answer quality.")
