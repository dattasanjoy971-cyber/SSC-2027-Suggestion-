#!/usr/bin/env python3
"""Structural and item-count audit for the English First Paper passage bank."""
from pathlib import Path
from collections import Counter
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
if len(seen) != 20 or len(unseen) != 20:
    errors.append(f"Target is exactly 20 Seen + 20 Unseen; found {len(seen)} + {len(unseen)}")

seen_passages = {}
for n in seen:
    start = text.find(f"### A. Seen Passage Model {n}")
    end = text.find("### B. Unseen Passage Model", start)
    block = text[start:end if end >= 0 else len(text)]
    passage = block.split("#### Question 1.", 1)[0]
    passage = re.sub(r"^###.*\n", "", passage, count=1)
    passage = re.sub(r"^\*.*\n", "", passage, count=1, flags=re.M)
    passage_words = re.findall(r"[a-z]+", passage.lower())
    if len(passage_words) < 100:
        errors.append(f"Seen Model {n}: practice passage should contain at least 100 words; found {len(passage_words)}")
    normalized_passage = " ".join(passage_words)
    if normalized_passage in seen_passages:
        errors.append(f"Seen Model {n}: exact duplicate of Seen Model {seen_passages[normalized_passage]}")
    else:
        seen_passages[normalized_passage] = n
    for phrase in ("Choose the correct answer. (1×7=7)", "Answer the following questions. (2×5=10)", "Fill in the gaps with suitable words. (1×5=5)", "**Answer key:**", "**Model answers**"):
        if phrase not in block:
            errors.append(f"Seen Model {n}: missing {phrase}")
    mcq = block.split("#### Question 1.", 1)[-1].split("**Answer key:**", 1)[0]
    short = block.split("#### Question 2.", 1)[-1].split("**Model answers**", 1)[0]
    gap = block.split("#### Question 3.", 1)[-1].split("**Answers:**", 1)[0]
    if len(re.findall(r"^\d+\.", mcq, re.M)) != 7:
        errors.append(f"Seen Model {n}: MCQ item count is not 7")
    if len(re.findall(r"^\d+\.", short, re.M)) != 5:
        errors.append(f"Seen Model {n}: short-answer item count is not 5")
    if len(re.findall(r"\([a-e]\)\s*_+", gap)) != 5:
        errors.append(f"Seen Model {n}: gap-fill blank count is not 5")
    key = re.search(r"\*\*Answer key:\*\*\s*([^\n]+)", block)
    answers = re.findall(r"\d+\(([a-d])\)", key.group(1)) if key else []
    if len(answers) != 7:
        errors.append(f"Seen Model {n}: answer key must contain 7 MCQ answers")
    elif max(Counter(answers).values()) > 3:
        errors.append(f"Seen Model {n}: MCQ correct options are too concentrated in one position")
    model_answers = block.split("**Model answers**", 1)[-1].split("#### Question 3.", 1)[0]
    gap_answers = block.split("**Answers:**", 1)[-1]
    if len(re.findall(r"^\d+\.", model_answers, re.M)) != 5:
        errors.append(f"Seen Model {n}: must provide five short-answer model answers")
    if len(re.findall(r"\([a-e]\)", gap_answers)) != 5:
        errors.append(f"Seen Model {n}: gap-fill answer key must contain five answers")

unseen_passages = {}
for n in unseen:
    start = text.find(f"### B. Unseen Passage Model {n}")
    end = text.find("## Model Pair", start + 10)
    block = text[start:end if end >= 0 else len(text)]
    passage = block.split("#### Question 4.", 1)[0]
    passage = re.sub(r"^###.*\n", "", passage, count=1)
    passage = re.sub(r"^\*Original[^\n]*\n", "", passage, count=1, flags=re.M)
    passage_words = re.findall(r"[a-z]+", passage.lower())
    if len(passage_words) < 100:
        errors.append(f"Unseen Model {n}: passage should contain at least 100 words; found {len(passage_words)}")
    normalized_passage = " ".join(passage_words)
    if normalized_passage in unseen_passages:
        errors.append(f"Unseen Model {n}: exact duplicate of Unseen Model {unseen_passages[normalized_passage]}")
    else:
        unseen_passages[normalized_passage] = n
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
    info = block.split("#### Question 4.", 1)[-1].split("#### Question 5.", 1)[0]
    matching = block.split("#### Question 6.", 1)[-1].split("#### Question 7.", 1)[0]
    rearranging = block.split("#### Question 7.", 1)[-1].split("**Correct order:**", 1)[0]
    if len(re.findall(r"\([a-e]\)\s*_+", info)) != 5:
        errors.append(f"Unseen Model {n}: information-transfer blank count is not 5")
    info_answers = info.split("**Answers:**", 1)[-1]
    if len(re.findall(r"\([a-e]\)", info_answers)) != 5:
        errors.append(f"Unseen Model {n}: information-transfer answer key must contain five answers")
    if "**Model summary:**" not in block:
        errors.append(f"Unseen Model {n}: missing model summary answer")
    rows = [line for line in matching.splitlines() if re.match(r"^\|\s*\([a-e]\)", line)]
    if len(rows) != 5:
        errors.append(f"Unseen Model {n}: matching table must have 5 rows")
    row_a, row_b, row_c = [], [], []
    for line in rows:
        a = re.search(r"\(([a-e])\)", line)
        b = re.search(r"\(((?:i{1,3}|iv|v))\)", line)
        c = re.search(r"\(([p-t])\)", line)
        if not (a and b and c):
            errors.append(f"Unseen Model {n}: malformed matching row: {line}")
        else:
            row_a.append(a.group(1)); row_b.append(b.group(1)); row_c.append(c.group(1))
    if any(len(set(col)) != 5 for col in (row_a, row_b, row_c)):
        errors.append(f"Unseen Model {n}: matching table columns must each contain five unique labels")
    match_answers = re.findall(r"\(([a-e])\)-\(((?:i{1,3}|iv|v))\)-\(([p-t])\)", matching)
    if len(match_answers) != 5 or len({a for a, _, _ in match_answers}) != 5 or len({b for _, b, _ in match_answers}) != 5 or len({c for _, _, c in match_answers}) != 5:
        errors.append(f"Unseen Model {n}: matching answer key must map five unique A/B/C parts")
    elif set(a for a, _, _ in match_answers) != set(row_a) or set(b for _, b, _ in match_answers) != set(row_b) or set(c for _, _, c in match_answers) != set(row_c):
        errors.append(f"Unseen Model {n}: matching answer key labels do not match table labels")
    labels = re.findall(r"^\(([a-h])\)", rearranging, re.M)
    order_line = re.search(r"\*\*Correct order:\*\*\s*([^\n]+)", block)
    order = re.findall(r"\(?([a-h])\)?(?=,|\.|$)", order_line.group(1)) if order_line else []
    if len(labels) != 8 or set(labels) != set("abcdefgh"):
        errors.append(f"Unseen Model {n}: rearranging must contain labels a-h exactly once")
    if len(order) != 8 or set(order) != set("abcdefgh"):
        errors.append(f"Unseen Model {n}: correct order must be a permutation of a-h")
    elif "".join(order) == "abcdefgh":
        errors.append(f"Unseen Model {n}: rearranging statements are not shuffled")

if errors:
    print("English First Paper passage-model audit FAILED:")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print(f"English First Paper passage-model audit PASSED: {len(seen)} Seen + {len(unseen)} Unseen models.")
print("Verified item counts, answer-key structure, 100+ word unique Seen and Unseen passages, matching permutations and rearranging permutations.")
print("This automated audit does not certify source fidelity, factual accuracy or subject-specialist approval.")
