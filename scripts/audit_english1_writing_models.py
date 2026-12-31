#!/usr/bin/env python3
"""Structural audit for English First Paper writing models."""
from pathlib import Path
import re
import sys

file = Path(__file__).resolve().parents[1] / "book" / "18-english1-writing-models.md"
text = file.read_text(encoding="utf-8")
errors = []
stories = re.findall(r"^### Model \d{2} — ", text.split("## Part A — Completing Story", 1)[-1].split("## Part B — Dialogue Writing", 1)[0], re.M)
dialogues = re.findall(r"^### Model \d{2} — ", text[text.find("## Part B — Dialogue Writing"):], re.M)
if len(stories) != 20:
    errors.append(f"Expected 5 completing-story models, found {len(stories)}")
if len(dialogues) != 20:
    errors.append(f"Expected 5 dialogue models, found {len(dialogues)}")
part_a = text.split("## Part A — Completing Story", 1)[-1].split("## Part B — Dialogue Writing", 1)[0]
part_b = text.split("## Part B — Dialogue Writing", 1)[-1]
for n in range(1, 21):
    title = re.search(rf"^### Model {n:02d} — (.+)$", part_a, re.M)
    if not title:
        errors.append(f"Missing completing-story Model {n:02d}")
        continue
    start = part_a.find(title.group(0))
    end = part_a.find("### Model", start + 10)
    block = part_a[start:end if end >= 0 else len(part_a)]
    answer = block.split("**Model answer —", 1)[-1]
    words = re.findall(r"\b[\w’'-]+\b", answer)
    if len(words) < 100:
        errors.append(f"Completing-story Model {n:02d}: answer is too short ({len(words)} words)")
    if "**Moral:**" not in block:
        errors.append(f"Completing-story Model {n:02d}: missing moral")
for n in range(1, 21):
    title = re.search(rf"^### Model {n:02d} — (.+)$", part_b, re.M)
    if not title:
        errors.append(f"Missing dialogue Model {n:02d}")
        continue
    start = part_b.find(title.group(0))
    end = part_b.find("### Model", start + 10)
    block = part_b[start:end if end >= 0 else len(part_b)]
    turns = re.findall(r"^\*\*[A-Z][A-Za-z ]+:\*\*", block, re.M)
    if len(turns) < 10:
        errors.append(f"Dialogue Model {n:02d}: expected at least 10 speaking turns, found {len(turns)}")
if "all 20 models in each section are drafted here" not in text.casefold():
    errors.append("Full 20-of-20 progress disclosure missing")
if errors:
    print("English First Paper writing-model audit FAILED:")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print("English First Paper writing-model audit PASSED: 20 completing stories + 20 dialogues.")
print("This structural audit does not certify language quality or subject-specialist approval.")
