# SSC 2027 — Evidence-led chapter priority and reliability protocol

## Purpose and promise boundary
This protocol is designed to improve preparation coverage and evidence quality. A chapter priority score is **not** the probability that a particular question will appear. No source can establish a guaranteed 70% or 80% common rate for a future public examination. The project may target 70–80% **verified syllabus coverage / practice readiness**, but must label that separately from actual exam-question overlap.

## 1. Unit of analysis
One row in `data/question-ledger.csv` represents one question or independently markable sub-question. Preserve:
- exam year, exam regime, board, subject, paper, section and printed question number;
- chapter and subtopic mapped to the 2027 full syllabus;
- question type: MCQ, short answer, creative/CQ, numerical, grammar, reading, writing, practical/diagram;
- source URL, page/item locator, source name and verification level;
- canonical question ID and duplicate group ID;
- answer verification and syllabus match.

Do not merge different questions merely because they test the same chapter or formula. Exact duplicates and meaning-equivalent variants are separate records linked by a duplicate group. Similar-topic questions remain separate.

## 2. Exam-regime controls
Use separate regimes:
- `regular_full`: normal full-syllabus public SSC exam.
- `2020_special`: preserve actual 2020 exam conditions; do not silently pool as a normal full-syllabus sitting.
- `2022_reduced`: reduced-syllabus exam; count only as reduced-syllabus evidence.
- `2021_no_regular_compulsory`: do not fabricate compulsory Bangla/English 2nd public papers. If an archive labels a 2021 item, inspect the actual paper and classify its provenance before counting.
- `school_test`, `model_test`, `commercial_suggestion`: separate from public board examinations.

The main recurrence calculation should use regular full-syllabus exam sessions only. Special-regime evidence can be displayed separately as supporting practice, never mixed into the denominator without an explicit sensitivity analysis.

## 3. Evidence grades
- **A — primary verified:** original board paper scan/PDF or official board source; year, board, subject and question locator are visible; question manually checked.
- **B — independently corroborated:** complete question is visible in a reputable archive with explicit year/board/subject; preferably cross-checked against a second independent source.
- **C — index only:** listing, aggregate counter, search snippet, inaccessible page, or partial question. Useful for source discovery only; excluded from recurrence percentages.
- **D — commercial/editorial:** publisher suggestion, coaching prediction, school test, model test. Useful for benchmarking question style and preparation breadth, not past-board frequency.
- **X — rejected:** wrong year/board/subject, duplicate misattribution, non-exam material, or unverifiable transcription.

A question cannot be Grade A solely because an archive page says “board question”. Require the paper itself or a reliable scan.

## 4. Deduplication
1. Normalize Unicode, whitespace, punctuation and common OCR errors; preserve original transcription separately.
2. Create a text fingerprint for exact normalized matches.
3. Manually review near-duplicates (changed names/numbers/context but same stem or same underlying task).
4. Keep each board-year occurrence as its own row; assign a shared `duplicate_group_id` and a single `canonical_question_id`.
5. Report both:
   - occurrence count = how many board/year papers contained it;
   - distinct canonical count = number of unique question forms.
6. For chapter recurrence, count at most one appearance per board-year exam session for a given canonical question. Never treat an archive's item counter as the number of original exam questions.

## 5. Chapter priority calculation
For each chapter and question type, calculate only from Grade A/B rows:
- `year_coverage`: number of eligible full-syllabus exam years containing at least one question from the chapter / number of eligible years with verified paper coverage for that subject.
- `board_spread`: number of distinct boards represented / number of boards with verified coverage.
- `question_density`: chapter's share of verified question occurrences, shown with raw numerator and denominator.
- `recent_signal`: weighted count of the latest three eligible full-syllabus exam years; show the raw years, not only the score.
- `coverage_confidence`: verified paper coverage (board-year-paper cells) / expected cells in the declared scope.

A provisional 100-point **study-priority index** may be calculated as:
- 40 points × year_coverage
- 25 points × board_spread
- 20 points × normalized question_density
- 15 points × normalized recent_signal

This is an editorial ranking for allocating revision time, **not** a calibrated prediction probability. Publish raw counts and coverage alongside every score. Do not calculate a chapter score if verified coverage is below 50% of the declared subject scope; mark it `insufficient evidence`.

## 6. A/B/C priority labels
- **A (high revision priority):** index >= 70, evidence coverage >= 70%, and presence in at least 3 eligible full-syllabus years.
- **B (medium):** index 40–69, or strong chapter recurrence but evidence coverage 50–69%.
- **C (foundation / low observed recurrence):** index < 40 with evidence coverage >= 50%.
- **NE (not enough evidence):** coverage < 50%, or chapter mapping unresolved.

A C label does not mean “skip”; full syllabus remains examinable. A/B/C labels must show the score, raw years, boards, question-type mix and evidence grade.

## 7. 70–80% target — correct interpretation
Track two separate progress metrics:
1. **Verified syllabus-practice coverage:** percentage of 2027 syllabus learning outcomes/chapter subtopics with at least one checked question and a checked answer in the book. Aim for 70–80% or higher.
2. **Past-paper evidence coverage:** percentage of target board-year-paper cells whose actual papers have been obtained and audited. Aim to raise this systematically.

Do **not** call either metric “70–80% common”. Actual future common rate can only be measured after the 2027 examination by matching the final paper to the book under a published matching rule.

## 8. Market comparison protocol
For Panjeree, Lecture and QNA:
- use only legally accessible public previews, sample pages, catalogue descriptions and publicly visible contents;
- record edition/year, subject, pages/sections sampled, question types, explanation/answer-key presence and source URL;
- compare structure and practice breadth, not hidden full-book contents;
- do not copy substantial copyrighted question text;
- tag publisher suggestions as Grade D and never feed them into board recurrence counts.
A publisher's own description is not independent proof of prediction accuracy.

## 9. Quality gates before a question enters the final suggestion
- 2027 syllabus match checked against the controlling NCTB notice and prescribed textbook.
- Correct subject, paper, year and board attribution.
- Chapter/subtopic mapping checked by a second pass.
- Answer and marking logic checked; numerical answers independently recalculated.
- Copyright-safe paraphrase where the source is a commercial book.
- Source and verification grade visible in the internal ledger.
- Model-test questions clearly marked as original practice, not past-board questions.

## 10. Reporting format
Every subject report must include:
- audited papers: boards × years × paper types;
- missing cells and inaccessible sources;
- A/B/C/NE chapter table with raw counts and denominator;
- MCQ / short / CQ / numerical / practical split;
- exact duplicates, near-duplicates and distinct canonical questions;
- answer-verification error log;
- public commercial-preview comparison and limitations.

Never publish a percentage without its numerator, denominator, scope, source grades and date of audit.

## Canonical-ID assignment safeguard
A unique `record_id` identifies an occurrence only. Do not populate `canonical_question_id` or `duplicate_group_id` with an occurrence-specific placeholder. Keep both blank until the complete question stem/independently markable sub-question has been compared for exact and near duplicates across board-years. Only then assign one canonical ID per verified question form and shared duplicate-group IDs to equivalent occurrences. Until that review, report occurrence rows only and do not publish distinct-question totals.
