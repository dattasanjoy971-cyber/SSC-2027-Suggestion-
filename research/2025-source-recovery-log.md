# 2025 source recovery log — 31 December 2026

## Newly retrieved question-paper compilations

This pass located and opened the following downloadable PDF sources. They are secondary compilations, not official board-hosted scans. They are suitable for question recovery and cross-checking, but each paper must be checked against a primary scan where available before it receives Grade A status.

| Subject | Source | Retrieved file | Current evidence |
|---|---|---|---|
| Physics | Chancellor Publications | [2025 Physics board questions and solutions](https://chancellorpb.com/wp-content/uploads/2025/07/12.-Physics-Board-Que.-Solution-2025-PDFCP.pdf) | 52 pages; Dhaka Board 2025 MCQ and CQ paper plus solution text are visible in the PDF. |
| Chemistry | Chancellor Publications | [2025 Chemistry board questions and solutions](https://chancellorpb.com/wp-content/uploads/2025/07/13.-Chemistry-Board-Que.-Solution-2025-PDFCP.pdf) | 60 pages; PDF retrieved. Full board/year inventory and item-level transcription still required. |
| Biology | Chancellor Publications | [2025 Biology board questions and solutions](https://chancellorpb.com/wp-content/uploads/2025/07/14.-Biology-Board.-Que.-Solution-2025-PDFCP.pdf) | 48 pages; PDF retrieved. Full board/year inventory and item-level transcription still required. |
| English 1st | RS Academy BD | [2025 English 1st board questions and solutions](https://rsacademybd.com/wp-content/uploads/2026/01/02-1.-SSC-English-Board-Questions-1st-Papers-1.pdf) | 28 pages; board sections for Dhaka, Rajshahi, Cumilla, Jashore, Chattogram, Sylhet, Barishal, Dinajpur and Mymensingh are visible. This is source availability, not yet a question ledger. |
| General Mathematics | RS Academy BD | [2025 Mathematics board questions and solutions](https://rsacademybd.com/wp-content/uploads/2026/01/03.-Math-Board-Question-Solution.pdf) | 69 pages; PDF retrieved; exact board/year inventory and item-level extraction remain. |
| Combined subjects | RS Academy BD | [2025 combined board question and solution compilation](https://rsacademybd.com/wp-content/uploads/2026/01/01.-SSC-B.-Q.-Somadhan-2025-QR-1.pdf) | 134 pages; broad compilation retrieved. Do not assign question records until each page is inventoried by subject, board and year. |


## English First Paper — nine-board PDF page inventory (new)

The 28-page RS Academy BD compilation was opened and its board sections were located. The page-level inventory is stored in `data/english1-2025-board-inventory.csv`:

| Board | PDF pages | Printed pages | Q1–2 reading theme |
|---|---:|---:|---|
| Dhaka | 1–3 | 135–137 | May Day and the eight-hour workday |
| Rajshahi | 4–6 | 138–140 | Shat Gambuj Mosque / Khalifatabad |
| Cumilla | 7–9 | 141–143 | Climate change / greenhouse gases |
| Jessore | 10–12 | 144–146 | Shat Gambuj Mosque / World Heritage |
| Chattogram | 13–15 | 147–149 | Mother Teresa / Nirmol Hriday |
| Sylhet | 16–19 | 150–153 | Renewable and non-renewable energy |
| Barishal | 20–22 | 154–156 | Greenhouse gases / fossil fuels / deforestation |
| Dinajpur | 23–25 | 157–159 | May Day / workers' rights |
| Mymensingh | 26–28 | 160–162 | Eid travel, family roots and identity |

The inventory also records visible Q3 gap-fill themes, Q4–5 biographical/information passages, Q6 matching themes, Q7 rearranging-story themes and writing prompts where inspected. Cells marked “Not inventoried” are intentionally left unresolved. This is a page/topic inventory, **not** item-level question transcription; no rows were added to `data/question-ledger.csv`, and all nine coverage rows retain `questions_transcribed=0`. The compilation follows the **2025 syllabus**, not the SSC 2027 format, and remains secondary evidence pending original board-paper cross-check.


### Observed cross-board topic overlaps (2025 only)

The opened compilation shows several repeated or closely related topics across boards:
- May Day / workers' eight-hour workday: Dhaka and Dinajpur.
- Shat Gambuj Mosque / Khalifatabad heritage: Rajshahi and Jessore.
- Dr. Muhammad Shahidullah biography: Dhaka and Jessore.
- Greenhouse gases / climate change: Cumilla and Barishal.

These are **topic-level overlaps**, not yet confirmed canonical duplicate groups. Exact wording, item order and question variants must be compared before assigning duplicate-group IDs or counting one shared question occurrence.

## What changed in the dataset

- Added six source entries to `data/source-register.csv`.
- Added nine 2025 English 1st paper source-availability rows to `data/board-year-coverage.csv`, one for each general education board. Each row correctly has `questions_transcribed=0` and `questions_answer_verified=0`: the paper PDFs are located, but no item-level records have been extracted in this pass.
- Existing 92 question-ledger occurrences remain unchanged. They are still a partial 2025 sample, not a complete decade dataset.
- Canonical IDs and duplicate-group IDs remain blank until complete question text is compared. No duplicate or recurrence claims have been fabricated.

## Next extraction order

1. Inventory each retrieved PDF page by page and create board/subject/paper/page locators.
2. Transcribe one row per independently markable question/sub-question into `data/question-ledger.csv`; capture exact source page and item number.
3. Cross-check scans against a second source; independently verify answer keys.
4. Map each item to the 2027 syllabus and classify the exam regime (regular full, 2020 special, 2021 no regular compulsory papers, 2022 reduced).
5. Deduplicate exact and near-duplicate questions across all board-years while preserving each occurrence.
6. Complete 2025 before moving to 2024, then 2023 down to 2016.

## Status

**2025: source recovery improved; question transcription still incomplete.**
No final ten-year chapter-frequency totals or database-derived final suggestion should be published until the ledger and coverage matrix demonstrate adequate, independently checked question-level coverage.

## Dhaka English First Paper — item-level locator transcription (new)

The Dhaka Board 2025 paper was read from the secondary compilation PDF, printed pages 135–137 (PDF pages 1–3). The item structure was entered into `data/question-ledger.csv` as 41 independently markable metadata records:

| Component | Records |
|---|---:|
| Q1 MCQ sub-items | 7 |
| Q2 short-answer sub-items | 5 |
| Q3 gap-fill blanks | 5 |
| Q4 information-transfer blanks | 5 |
| Q5 summary task | 1 |
| Q6 matching sentences | 5 |
| Q7 rearrangement fragments | 8 |
| Q8 paragraph prompt | 1 |
| Q9 completing-story prompt | 1 |
| Q10 chart-description prompt | 1 |
| Q11 email prompt | 1 |
| Q12 dialogue prompt | 1 |
| **Total** | **41** |

The ledger stores question number, independently markable sub-item locator, topic, question type, page locator and source provenance. It does **not** reproduce the full question text. The MCQ answers and written model answers have not been independently verified. Verification level remains B because the source is a secondary compilation; primary board scan cross-check is pending. The coverage matrix now records 41 transcribed metadata records and zero answer-verified records for this paper. This must not be interpreted as a fully verified paper or as 41 verbatim question stems.
