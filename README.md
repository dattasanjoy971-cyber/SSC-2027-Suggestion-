# SSC 2027 Suggestion & Answer Book

**Prepared by: Sanjoy datta** | Bangladesh SSC 2027

বাংলা ১ম/২য়, English 1st/2nd, সাধারণ গণিত, পদার্থবিজ্ঞান, রসায়ন ও জীববিজ্ঞানের জন্য অধ্যয়ন-নোট, মডেল অনুশীলন এবং ব্যাখ্যাসহ উত্তর এখানে সংরক্ষিত হচ্ছে।

## Current status
- Eight subject/paper Markdown files now contain original practice questions, model answers and solution methods.
- The official 2027 marks distribution and research caveats are documented in `book/00-front-matter.md`.
- Source URLs and verification status are tracked in `data/source-register.csv`.
- **Not yet a completed ten-year board-question audit.** Many exact past questions still need year/board/page-level verification; no model practice question is represented as a verbatim past board question.
- PDF build workflow is configured, but GitHub has not yet returned a workflow run. The downloadable PDF is therefore not verified as generated yet.

## PDF
After a successful Actions run, the workflow commits:
`dist/SSC_2027_Suggestion_Sanjoy_Datta.pdf`
It also uploads an artifact named `SSC-2027-Suggestion-PDF`.

## Build locally
```bash
python -m pip install -r requirements.txt
python scripts/build_book.py
```

## Research standards
Use the 2027 NCTB syllabus as the controlling source. Compare 2016–2025 papers, tagging 2020 and 2022 exceptional syllabus conditions and the 2021 exam interruption separately. Give priority based on verified recurrence and syllabus relevance, not odd/even-year assumptions. Never promise guaranteed common questions.

## Sources
- NCTB SSC 2027 syllabus/marks: https://bkhsl.edu.bd/uploads/file_uploads/ssc_exam_2027.pdf
- Dhaka Education Board setter/moderator guidance: https://dhakaeducationboard.gov.bd/index.php/site/cms/24590
- Satt Academy board archive: https://sattacademy.com/board-exams/নবম-দশম-শ্রেণি-মাধ্যমিক
- Proyash archive: https://proyash.study/past-questions/ssc/all-board
- Somadhan archive: https://somadhan.app/board-questions
- Nobodoot test-paper downloads: https://www.nobodoot.com/index.php/downloads
- Udvash question-bank index: https://udvash.com/

## Preliminary research audit
The first evidence-based 2016–2025 source audit is in `research/2016-2025-preliminary-audit.md`. It distinguishes visible question-level evidence from archive-only coverage and does not claim recurrence until cross-year extraction is complete.
