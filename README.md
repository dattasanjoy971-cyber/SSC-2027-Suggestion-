# SSC 2027 Suggestion & Answer Book

**Prepared by: Sanjoy datta** | Bangladesh SSC 2027

বাংলা ১ম/২য়, English 1st/2nd, সাধারণ গণিত, পদার্থবিজ্ঞান, রসায়ন ও জীববিজ্ঞানের প্রস্তুতির জন্য নোট, মৌলিক মডেল প্রশ্ন, ব্যাখ্যাসহ উত্তর, MCQ, ব্যবহারিক প্রস্তুতি ও পুনরাবৃত্তি পরিকল্পনা।

## Book contents
- `book/00-front-matter.md`: ব্যবহারবিধি, মানবণ্টন, গবেষণার সীমা।
- `book/01`–`book/08`: আটটি বিষয়/পত্রের প্রাথমিক বিষয়ভিত্তিক অধ্যয়ন ও অনুশীলন।
- `book/09-complete-practice-volume.md`: আট বিষয়ের অতিরিক্ত অধ্যায়ভিত্তিক মডেল অনুশীলন, উত্তর, সূত্র ও মডেল টেস্ট।

## Research status — read before relying on predictions
এটি পূর্ণাঙ্গ প্রস্তুতি-সহায়ক মডেল বই, কিন্তু ২০১৬–২০২৫ সালের প্রতিটি বোর্ডের প্রতিটি প্রশ্নের সম্পূর্ণ, duplicate-মুক্ত census নয়। কয়েকটি আর্কাইভে year/board/topic coverage ও aggregate counts পাওয়া গেছে; সব মূল প্রশ্নপত্র প্রশ্ন-নম্বর/পৃষ্ঠা ধরে যাচাই করা হয়নি। বাংলা ২য় ও English 2nd-এর পূর্ণ ১০ বছরের গণনা অসম্পূর্ণ। ২০২০/২০২২-এর বিশেষ সিলেবাস ও ২০২১ সালের নিয়মিত পরীক্ষা-বিরতি আলাদা বিবেচনা করতে হবে। Archive item count-কে unique প্রশ্নসংখ্যা বা ২০২৭-এ আসার সম্ভাবনা বলা হয়নি। কোনো guaranteed common দাবি করা হয় না।

## PDF download
Successful GitHub Actions run commits:
`dist/SSC_2027_Suggestion_Sanjoy_Datta.pdf`

Direct download (available after the workflow succeeds):
https://raw.githubusercontent.com/dattasanjoy971-cyber/SSC-2027-Suggestion-/main/dist/SSC_2027_Suggestion_Sanjoy_Datta.pdf

Workflow: https://github.com/dattasanjoy971-cyber/SSC-2027-Suggestion-/actions

## Build locally
```bash
python -m pip install -r requirements.txt
python scripts/build_book.py
```

## Sources
- NCTB-titled SSC 2027 assessment notice (government e-Gov Cloud): https://drive.egovcloud.gov.bd/index.php/s/gFsEkHX33WKLut2/download
- 2027 subject chapter crosswalk index: https://www.shikkhaweb.com/ssc/2027/syllabus
- NCTB-titled SSC 2027 marks instruction copy: https://bkhsl.edu.bd/uploads/file_uploads/ssc_exam_2027.pdf
- Dhaka Education Board question-setter/moderator materials: https://dhakaeducationboard.gov.bd/index.php/site/cms/24590
- Satt Academy board archive: https://sattacademy.com/board-exams/নবম-দশম-শ্রেণি-মাধ্যমিক
- Proyash archive: https://proyash.study/past-questions/ssc/all-board
- ExaminerPro: https://examinerpro.com/
- NCTB official website: https://nctb.gov.bd/

## Research files
- `research/2027-chapter-crosswalk.md`
- `research/2016-2025-preliminary-audit.md`
- `research/question-ledger-template.csv`
- `data/source-register.csv`


## বাংলা ২য় ও English 2nd: পূর্ণাঙ্গ revision ও decade audit
- `book/02-bangla-2nd.md`: ২০২৭ কাঠামো, ব্যাকরণ MCQ, ছয় ধরনের নির্মিতি, নমুনা উত্তর ও মডেল টেস্ট।
- `book/04-english-2nd.md`: ২০২৭ grammar/writing pattern, দুইটি grammar practice set, writing models ও model test।
- `research/language-paper-10-year-audit.md`: ২০১৬–২০২৫ public archive coverage, board/year index, source confidence, ২০২১/২০২২ syllabus regime এবং GitHub repository review।

**গুরুত্বপূর্ণ:** archive counter-কে unique original question count বলা হয়নি। পূর্ণ original-paper deduplication ledger না হওয়া পর্যন্ত ১০০% common বা exact decade unique total দাবি করা হবে না.


## Evidence-led research upgrade
- `data/question-ledger.csv`: question-level audit schema (one row per question occurrence; duplicates linked, not erased).
- `research/evidence-led-priority-methodology.md`: evidence grades, deduplication, exam-regime controls and transparent A/B/C study-priority index.
- `research/archive-discovery-and-market-benchmark.md`: additional public archives and Panjeree catalogue methodology.

**Target interpretation:** 70–80% is a target for verified syllabus-practice coverage, not a promised 70–80% common probability. Only Grade A/B question-level records enter recurrence calculations; archive counters and commercial suggestions do not.
