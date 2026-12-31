#!/usr/bin/env python3
"""Structural audit for the English First Paper 20 Seen + 20 Unseen passage bank."""
from pathlib import Path
import re
import sys

path = Path(__file__).resolve().parents[1] / "book" / "16-english1-passage-models.md"
text = path.read_text(encoding="utf-8")
seen = re.findall(r"^### A\. Seen Passage Model (\d{2})", text, re.M)
unseen = re.findall(r"^### B\. Unseen Passage Model (\d{2})", text, re.M)
errors = []
if seen != ["01", "02", "03"]:
    errors.append(f"Seen models currently expected [01,02,03], found {seen}")
if unseen != ["01", "02", "03"]:
    errors.append(f"Unseen models currently expected [01,02,03], found {unseen}")
for n in ("01", "02", "03"):
    if f"### A. Seen Passage Model {n}" not in text:
        errors.append(f"Missing Seen Model {n}")
    if f"### B. Unseen Passage Model {n}" not in text:
        errors.append(f"Missing Unseen Model {n}")
# Ensure each Seen model has the three required item groups.
for n in ("01", "02", "03"):
    start = text.find(f"### A. Seen Passage Model {n}")
    end = text.find("### B. Unseen Passage Model", start)
    block = text[start:end if end >= 0 else len(text)]
    for phrase in ("Choose the correct answer. (1×7=7)", "Answer the following questions. (2×5=10)", "Fill in the gaps with suitable words. (1×5=5)", "**Answer key:**", "**Model answers**"):
        if phrase not in block:
            errors.append(f"Seen Model {n}: missing {phrase}")
# Ensure each Unseen model has all four item types and answers.
for n in ("01", "02", "03"):
    start = text.find(f"### B. Unseen Passage Model {n}")
    end = text.find("## Model Pair", start + 10)
    block = text[start:end if end >= 0 else len(text)]
    for phrase in ("Complete the table with information from the passage. (1×5=5)", "Write a summary of the passage. (10)", "Match the parts in columns A, B and C", "Rearrange the following sentences in the correct order. (1×8=8)", "**Answers:**", "**Model summary:**", "**Correct order:**"):
        if phrase not in block:
            errors.append(f"Unseen Model {n}: missing {phrase}")
if errors:
    print("English First Paper passage-model audit FAILED:")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print("English First Paper passage-model audit PASSED: 3 Seen + 3 Unseen models structurally present.")
print("This audit checks structure only; it does not certify source accuracy or answer quality.")
