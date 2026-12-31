#!/usr/bin/env python3
"""Structural audit for English First Paper poem/story question models."""
from pathlib import Path
import re
import sys

file = Path(__file__).resolve().parents[1] / "book" / "17-english1-poem-story-models.md"
text = file.read_text(encoding="utf-8")
errors = []
for kind, label in (("poem", "Question 8"), ("story", "Question 9")):
    headings = re.findall(rf"^### {label}\. Answer any five", text, re.M)
    if len(headings) != 20:
        errors.append(f"Expected 5 {kind} question sets; found {len(headings)}")
    for n in range(1, 21):
        start = text.find(f"## Model Set {n:02d}")
        if start < 0:
            errors.append(f"Missing Model Set {n:02d}")
            continue
        end = text.find("## Model Set", start + 10)
        block = text[start:end if end >= 0 else len(text)]
        marker = f"### {label}."
        qstart = block.find(marker)
        if qstart < 0:
            errors.append(f"Model {n:02d}: missing {kind} section")
            continue
        other = "### Question 9." if kind == "poem" else None
        qend = block.find(other, qstart + 10) if other else -1
        section = block[qstart:qend if qend >= 0 else len(block)]
        questions = re.findall(r"^\d+\.\s+.+", section, re.M)
        answers = re.findall(r"^\s*\*\*Model answer:\*\*", section, re.M)
        if len(questions) != 8:
            errors.append(f"Model {n:02d} {kind}: expected 8 questions, found {len(questions)}")
        if len(answers) != 8:
            errors.append(f"Model {n:02d} {kind}: expected 8 model answers, found {len(answers)}")
        if "2×5=10" not in section:
            errors.append(f"Model {n:02d} {kind}: missing 2×5=10 mark instruction")

if "all 20 model sets in each section" not in text:
    errors.append("Progress disclosure for the staged 20-set target is missing")
if errors:
    print("English First Paper literature-model audit FAILED:")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print("English First Paper literature-model audit PASSED: 20 poem sets + 20 story sets; 320 questions and 320 model answers.")
print("This structural audit does not certify literary interpretation or subject-specialist approval.")
