# ২০১৬–২০২৫: পূর্ণাঙ্গ বোর্ড প্রশ্ন-ডেটাবেজ

## বইয়ের এই অংশে কী থাকবে
এই অধ্যায়ে ২০১৬ থেকে ২০২৫ পর্যন্ত আটটি নির্বাচিত পত্রের প্রতিটি প্রাপ্ত ও যাচাইকৃত বোর্ড প্রশ্ন occurrence অন্তর্ভুক্ত হবে। ডেটা-টেবিলটি `data/question-ledger.csv`-এ canonical source of truth হিসেবে রাখা হবে; PDF তৈরির সময় বিষয়, সাল, বোর্ড, অধ্যায় ও প্রশ্নের ধরন অনুযায়ী সাজানো appendix-এ রূপান্তর করতে হবে।

## প্রতিটি রেকর্ডের আবশ্যিক ক্ষেত্র
| ক্ষেত্র | বিবরণ |
|---|---|
| record_id | প্রতিটি occurrence-এর অনন্য ID |
| exam_year / exam_regime | সাল ও full/special/reduced regime |
| board | সংশ্লিষ্ট শিক্ষা বোর্ড |
| subject / paper | বিষয় ও পত্র |
| section / question_no | MCQ, short, CQ, numerical ইত্যাদি এবং মুদ্রিত নম্বর |
| chapter / subtopic | ২০২৭ সিলেবাসের অধ্যায় ও উপবিষয় |
| question_type | MCQ, short, CQ, numerical, grammar, reading, writing, practical/diagram |
| canonical_question_id | প্রশ্নের normalized মূল পরিচয় |
| duplicate_group_id | একই/সমতুল্য প্রশ্নের occurrence group |
| source_name / source_url / source_page_or_item | যাচাইযোগ্য উৎস-লোকেটর |
| verification_level | A/B/C/D/X evidence grade |
| transcription_status | pending/checked/corrected |
| answer_verified | yes/no/pending |
| syllabus_2027_match | yes/no/review |

## প্রকাশনার নীতি
- প্রতিটি বোর্ড-বছরের occurrence আলাদা থাকবে, এমনকি প্রশ্নটি অন্য বোর্ডে পুনরাবৃত্ত হলেও।
- ডেটাবেজে প্রশ্নের সম্পূর্ণ রেকর্ড থাকবে; duplicate group বিশ্লেষণের সুবিধার জন্য, রেকর্ড মুছে ফেলার জন্য নয়।
- A/B grade-এর যাচাইকৃত রেকর্ডই recurrence calculation-এ ঢুকবে। C grade index-only তথ্য গণনায় ঢুকবে না।
- ২০২০, ২০২১ ও ২০২২-এর বিশেষ regime আলাদা থাকবে।
- মূল প্রশ্নের source URL এবং page/item locator থাকবে। উৎস না পাওয়া গেলে সংশ্লিষ্ট cell missing হিসেবে চিহ্নিত হবে।
- প্রশ্নের উত্তর বইয়ে দিলে answer verification status দেখাতে হবে।
- কপিরাইটযুক্ত প্রশ্নপত্রের দীর্ঘ অংশ অপ্রয়োজনে পুনর্মুদ্রণ নয়; প্রয়োজনীয় প্রশ্ন-তথ্য/সংক্ষিপ্ত উপস্থাপন, সূত্র-নির্দেশ ও নিজস্ব ব্যাখ্যা ব্যবহার করতে হবে।

## PDF-তে উপস্থাপন
প্রথমে দশ বছরের coverage summary, তারপর আটটি পত্রের জন্য পৃথক অংশ। প্রতিটি অংশে:
1. বছর × বোর্ড × প্রশ্নপত্রের coverage;
2. প্রশ্নের ধরনভিত্তিক index;
3. অধ্যায়/উপবিষয়ভিত্তিক প্রশ্ন occurrence;
4. duplicate group এবং distinct canonical question count;
5. উৎস ও verification grade;
6. answer-check status এবং missing-paper list।

## বর্তমান বাস্তব অবস্থা
`data/question-ledger.csv` বর্তমানে schema/header-সহ প্রস্তুত; এতে এখনো পূর্ণ দশ বছরের question rows নেই। তাই এই মুহূর্তে পূর্ণ ডেটাবেজ বা সম্পূর্ণ recurrence total দাবি করা হচ্ছে না। মূল প্রশ্নপত্র সংগ্রহ ও যাচাই শেষ হলেই এই অধ্যায়ের পূর্ণ টেবিল তৈরি হবে। কোনো অনুপস্থিত প্রশ্ন অনুমান করে যোগ করা যাবে না।

## ৬. বর্তমানে বইয়ের ডেটাবেজে অন্তর্ভুক্ত প্রশ্ন-রেকর্ড (প্রাথমিক batch)

নিচের ৩০টি রেকর্ড ২০২৫ সালের বাংলা ২য় পত্রের তিন বোর্ডের প্রথম ১০টি করে দৃশ্যমান MCQ metadata। এটি ২০১৬–২০২৫ পূর্ণ ডেটাবেজ নয়; কেবল বর্তমান সংগ্রহ-অগ্রগতির প্রকাশ্য appendix। CSV-তে বর্তমানে মোট ৯২টি আংশিক ২০২৫ occurrence row আছে; PDF-তে এই ৩০টি কেবল নমুনা হিসেবে ছাপা হয়েছে, বাকি row-গুলোও এখনো পূর্ণ decade coverage নয়। প্রতিটি রেকর্ডে মূল CSV-এর প্রশ্ন-পরিচয়, উৎস-লোকেটর, যাচাই অবস্থা এবং syllabus mapping status বজায় আছে।

### SSC25-DHK-BN2-MCQ-001
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Dhaka / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 1
- অধ্যায়/উপবিষয়: বাচ্য / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-DHK-001 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 1 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Chapter tag transcribed; primary board scan not yet cross-checked.

### SSC25-DHK-BN2-MCQ-002
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Dhaka / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 2
- অধ্যায়/উপবিষয়: যতিচিহ্ন / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-DHK-002 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 2 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Chapter tag transcribed; primary board scan not yet cross-checked.

### SSC25-DHK-BN2-MCQ-003
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Dhaka / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 3
- অধ্যায়/উপবিষয়: বাগধারা / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-DHK-003 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 3 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Chapter tag transcribed; primary board scan not yet cross-checked.

### SSC25-DHK-BN2-MCQ-004
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Dhaka / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 4
- অধ্যায়/উপবিষয়: প্রতিশব্দ / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-DHK-004 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 4 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Chapter tag transcribed; primary board scan not yet cross-checked.

### SSC25-DHK-BN2-MCQ-005
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Dhaka / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 5
- অধ্যায়/উপবিষয়: বিপরীত শব্দ / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-DHK-005 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 5 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Chapter tag transcribed; primary board scan not yet cross-checked.

### SSC25-DHK-BN2-MCQ-006
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Dhaka / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 6
- অধ্যায়/উপবিষয়: ধ্বনি ও বর্ণ / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-DHK-006 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 6 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Chapter tag transcribed; primary board scan not yet cross-checked.

### SSC25-DHK-BN2-MCQ-007
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Dhaka / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 7
- অধ্যায়/উপবিষয়: সন্ধি / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-DHK-007 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 7 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Chapter tag transcribed; primary board scan not yet cross-checked.

### SSC25-DHK-BN2-MCQ-008
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Dhaka / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 8
- অধ্যায়/উপবিষয়: সমাস প্রক্রিয়ায় শব্দ গঠন / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-DHK-008 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 8 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Chapter tag transcribed; primary board scan not yet cross-checked.

### SSC25-DHK-BN2-MCQ-009
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Dhaka / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 9
- অধ্যায়/উপবিষয়: প্রত্যয় দিয়ে শব্দ গঠন / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-DHK-009 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 9 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Chapter tag transcribed; primary board scan not yet cross-checked.

### SSC25-DHK-BN2-MCQ-010
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Dhaka / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 10
- অধ্যায়/উপবিষয়: উপসর্গ দিয়ে শব্দ গঠন / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-DHK-010 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 10 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Chapter tag transcribed; primary board scan not yet cross-checked.

### SSC25-MYM-BN2-MCQ-001
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Mymensingh / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 1
- অধ্যায়/উপবিষয়: বাংলা ভাষার রীতি ও বিভাজন / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-MYM-001 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ময়মনসিংহ-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 1 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked.

### SSC25-MYM-BN2-MCQ-002
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Mymensingh / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 2
- অধ্যায়/উপবিষয়: বাংলা ভাষার রীতি ও বিভাজন / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-MYM-002 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ময়মনসিংহ-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 2 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked.

### SSC25-MYM-BN2-MCQ-003
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Mymensingh / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 3
- অধ্যায়/উপবিষয়: বাগযন্ত্র / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-MYM-003 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ময়মনসিংহ-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 3 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked.

### SSC25-MYM-BN2-MCQ-004
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Mymensingh / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 4
- অধ্যায়/উপবিষয়: প্রতিশব্দ / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-MYM-004 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ময়মনসিংহ-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 4 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked.

### SSC25-MYM-BN2-MCQ-005
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Mymensingh / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 5
- অধ্যায়/উপবিষয়: স্বরধ্বনি / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-MYM-005 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ময়মনসিংহ-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 5 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked.

### SSC25-MYM-BN2-MCQ-006
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Mymensingh / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 6
- অধ্যায়/উপবিষয়: সর্বনাম / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-MYM-006 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ময়মনসিংহ-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 6 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked.

### SSC25-MYM-BN2-MCQ-007
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Mymensingh / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 7
- অধ্যায়/উপবিষয়: বিশেষণ / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-MYM-007 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ময়মনসিংহ-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 7 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked.

### SSC25-MYM-BN2-MCQ-008
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Mymensingh / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 8
- অধ্যায়/উপবিষয়: সরল, জটিল ও যৌগিক বাক্য / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-MYM-008 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ময়মনসিংহ-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 8 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked.

### SSC25-MYM-BN2-MCQ-009
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Mymensingh / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 9
- অধ্যায়/উপবিষয়: ক্রিয়াবিশেষণ / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-MYM-009 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ময়মনসিংহ-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 9 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked.

### SSC25-MYM-BN2-MCQ-010
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Mymensingh / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 10
- অধ্যায়/উপবিষয়: যোজক / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-MYM-010 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ময়মনসিংহ-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 10 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked.

### SSC25-JES-BN2-MCQ-001
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Jessore / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 1
- অধ্যায়/উপবিষয়: বাগযন্ত্র / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-JES-001 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-যশোর-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 1 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked; cross-board duplicate review pending.

### SSC25-JES-BN2-MCQ-002
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Jessore / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 2
- অধ্যায়/উপবিষয়: ধ্বনি ও বর্ণ / স্বরধ্বনি / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-JES-002 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-যশোর-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 2 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked; cross-board duplicate review pending.

### SSC25-JES-BN2-MCQ-003
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Jessore / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 3
- অধ্যায়/উপবিষয়: শব্দদ্বিত্ব / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-JES-003 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-যশোর-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 3 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked; cross-board duplicate review pending.

### SSC25-JES-BN2-MCQ-004
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Jessore / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 4
- অধ্যায়/উপবিষয়: বিশেষণ / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-JES-004 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-যশোর-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 4 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked; cross-board duplicate review pending.

### SSC25-JES-BN2-MCQ-005
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Jessore / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 5
- অধ্যায়/উপবিষয়: ধ্বনি ও বর্ণ / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-JES-005 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-যশোর-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 5 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked; cross-board duplicate review pending.

### SSC25-JES-BN2-MCQ-006
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Jessore / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 6
- অধ্যায়/উপবিষয়: ধ্বনি ও বর্ণ / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-JES-006 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-যশোর-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 6 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked; cross-board duplicate review pending.

### SSC25-JES-BN2-MCQ-007
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Jessore / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 7
- অধ্যায়/উপবিষয়: বর্ণের উচ্চারণ / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-JES-007 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-যশোর-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 7 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked; cross-board duplicate review pending.

### SSC25-JES-BN2-MCQ-008
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Jessore / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 8
- অধ্যায়/উপবিষয়: অনুসর্গ / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-JES-008 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-যশোর-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 8 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked; cross-board duplicate review pending.

### SSC25-JES-BN2-MCQ-009
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Jessore / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 9
- অধ্যায়/উপবিষয়: উপসর্গ দিয়ে শব্দ গঠন / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-JES-009 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-যশোর-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 9 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked; cross-board duplicate review pending.

### SSC25-JES-BN2-MCQ-010
- সাল/পরীক্ষার ধরন: 2025 / regular_full
- বোর্ড ও পত্র: Jessore / Bangla 2nd
- বিভাগ/প্রশ্ন নম্বর: MCQ / 10
- অধ্যায়/উপবিষয়: প্রত্যয় দিয়ে শব্দ গঠন / —
- প্রশ্নের ধরন: MCQ
- Canonical ID / Duplicate group: SSC25-BN2-JES-010 / —
- উৎস: Satt Academy — https://sattacademy.com/board-exams/বাংলা-২য়-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-যশোর-বোর্ড-2025/mcq
- উৎস-লোকেটর: page 1, item 10 (HTML archive)
- যাচাই/ট্রান্সক্রিপশন: B / metadata checked; full stem visible
- উত্তর যাচাই / ২০২৭ সিলেবাস মিল: pending / review
- নোট: Archive transcription; primary board scan not yet cross-checked; cross-board duplicate review pending.

## ৭. এই batch-এর completeness warning
এই appendix-এ ৩০টি রেকর্ড আছে; এগুলো কেবল ২০২৫ বাংলা ২য় পত্রের ঢাকা, ময়মনসিংহ ও যশোর বোর্ডের ৩০টি দৃশ্যমান প্রশ্নের মধ্যে প্রথম ১০টি করে। প্রতিটি বোর্ডের বাকি ২০টি MCQ, CQ/লিখিত অংশ, অন্য বিষয়, অন্য বছর ও অন্য বোর্ড এখনো সংগ্রহাধীন। সুতরাং এই batch-কে পূর্ণ দশ বছরের ডেটাবেজ বা পূর্ণ সাজেশন হিসেবে ব্যবহার করা যাবে না।

## ৮. ২০২৫ ঢাকা পদার্থবিজ্ঞান: দৃশ্যমান প্রশ্ন-রেকর্ড

### SSC25-DHK-PHY-MCQ-01
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Physics Theory
- বিভাগ/নম্বর/ধরন: MCQ / 1 / MCQ
- অধ্যায়: ভৌত রাশি এবং তার পরিমাপ
- উৎস-লোকেটর: Satt Academy, visible page 1, MCQ item 1
- URL: https://sattacademy.com/board-exams/পদার্থবিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review
- নোট: Question stem visible in archive; original board scan and full page-set not yet cross-checked; answer verification pending.

### SSC25-DHK-PHY-MCQ-02
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Physics Theory
- বিভাগ/নম্বর/ধরন: MCQ / 2 / MCQ
- অধ্যায়: ভৌত রাশি এবং তার পরিমাপ
- উৎস-লোকেটর: Satt Academy, visible page 1, MCQ item 2
- URL: https://sattacademy.com/board-exams/পদার্থবিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review
- নোট: Question stem visible in archive; original board scan and full page-set not yet cross-checked; answer verification pending.

### SSC25-DHK-PHY-MCQ-03
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Physics Theory
- বিভাগ/নম্বর/ধরন: MCQ / 3 / MCQ
- অধ্যায়: চল বিদ্যুৎ
- উৎস-লোকেটর: Satt Academy, visible page 1, MCQ item 3
- URL: https://sattacademy.com/board-exams/পদার্থবিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review
- নোট: Question stem visible in archive; original board scan and full page-set not yet cross-checked; answer verification pending.

### SSC25-DHK-PHY-MCQ-04
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Physics Theory
- বিভাগ/নম্বর/ধরন: MCQ / 4 / MCQ
- অধ্যায়: কাজ, ক্ষমতা ও শক্তি
- উৎস-লোকেটর: Satt Academy, visible page 1, MCQ item 4
- URL: https://sattacademy.com/board-exams/পদার্থবিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review
- নোট: Question stem visible in archive; original board scan and full page-set not yet cross-checked; answer verification pending.

### SSC25-DHK-PHY-MCQ-05
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Physics Theory
- বিভাগ/নম্বর/ধরন: MCQ / 5 / MCQ
- অধ্যায়: আলোর প্রতিসরণ
- উৎস-লোকেটর: Satt Academy, visible page 1, MCQ item 5
- URL: https://sattacademy.com/board-exams/পদার্থবিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review
- নোট: Question stem visible in archive; original board scan and full page-set not yet cross-checked; answer verification pending.

### SSC25-DHK-PHY-MCQ-06
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Physics Theory
- বিভাগ/নম্বর/ধরন: MCQ / 6 / MCQ
- অধ্যায়: বস্তুর ওপর তাপের প্রভাব
- উৎস-লোকেটর: Satt Academy, visible page 1, MCQ item 6
- URL: https://sattacademy.com/board-exams/পদার্থবিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review
- নোট: Question stem visible in archive; original board scan and full page-set not yet cross-checked; answer verification pending.

### SSC25-DHK-PHY-MCQ-07
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Physics Theory
- বিভাগ/নম্বর/ধরন: MCQ / 7 / MCQ
- অধ্যায়: ভৌত রাশি এবং তার পরিমাপ
- উৎস-লোকেটর: Satt Academy, visible page 1, MCQ item 7
- URL: https://sattacademy.com/board-exams/পদার্থবিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review
- নোট: Question stem visible in archive; original board scan and full page-set not yet cross-checked; answer verification pending.

### SSC25-DHK-PHY-MCQ-08
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Physics Theory
- বিভাগ/নম্বর/ধরন: MCQ / 8 / MCQ
- অধ্যায়: ভৌত রাশি এবং তার পরিমাপ
- উৎস-লোকেটর: Satt Academy, visible page 1, MCQ item 8
- URL: https://sattacademy.com/board-exams/পদার্থবিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review
- নোট: Question stem visible in archive; original board scan and full page-set not yet cross-checked; answer verification pending.

### SSC25-DHK-PHY-CQ-01
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Physics Theory
- বিভাগ/নম্বর/ধরন: CQ / 1 / CQ
- অধ্যায়: বল
- উৎস-লোকেটর: Satt Academy, visible page 1, CQ item 1
- URL: https://sattacademy.com/board-exams/পদার্থবিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review
- নোট: Question stem visible in archive; original board scan and full page-set not yet cross-checked; answer verification pending.

### SSC25-DHK-PHY-CQ-02
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Physics Theory
- বিভাগ/নম্বর/ধরন: CQ / 2 / CQ
- অধ্যায়: বল
- উৎস-লোকেটর: Satt Academy, visible page 1, CQ item 2
- URL: https://sattacademy.com/board-exams/পদার্থবিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review
- নোট: Question stem visible in archive; original board scan and full page-set not yet cross-checked; answer verification pending.

**সীমাবদ্ধতা:** উৎস-পৃষ্ঠায় ২৫ MCQ ও ৪০ CQ item বলা হলেও এই batch-এ ৮টি MCQ এবং CQ stimulus-এর অধীনে দৃশ্যমান ২টি subquestion metadata-ই নথিভুক্ত হয়েছে। পূর্ণ প্রশ্নপত্র নয়।

## ৯. ২০২৫ ঢাকা সাধারণ গণিত: প্রথম ১০টি দৃশ্যমান MCQ

### SSC25-DHK-MATH-MCQ-01
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Mathematics General
- বিভাগ/প্রশ্ন নম্বর: MCQ / 1
- অধ্যায়: সেট ও ফাংশন
- উৎস: Satt Academy, page 1, item 1 — https://sattacademy.com/board-exams/গণিত-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-MATH-MCQ-02
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Mathematics General
- বিভাগ/প্রশ্ন নম্বর: MCQ / 2
- অধ্যায়: ত্রিকোণমিতিক অনুপাত
- উৎস: Satt Academy, page 1, item 2 — https://sattacademy.com/board-exams/গণিত-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-MATH-MCQ-03
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Mathematics General
- বিভাগ/প্রশ্ন নম্বর: MCQ / 3
- অধ্যায়: বীজগাণিতিক রাশি
- উৎস: Satt Academy, page 1, item 3 — https://sattacademy.com/board-exams/গণিত-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-MATH-MCQ-04
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Mathematics General
- বিভাগ/প্রশ্ন নম্বর: MCQ / 4
- অধ্যায়: বাস্তব সংখ্যা
- উৎস: Satt Academy, page 1, item 4 — https://sattacademy.com/board-exams/গণিত-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-MATH-MCQ-05
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Mathematics General
- বিভাগ/প্রশ্ন নম্বর: MCQ / 5
- অধ্যায়: সেট ও ফাংশন
- উৎস: Satt Academy, page 1, item 5 — https://sattacademy.com/board-exams/গণিত-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-MATH-MCQ-06
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Mathematics General
- বিভাগ/প্রশ্ন নম্বর: MCQ / 6
- অধ্যায়: সূচক ও লগারিদম
- উৎস: Satt Academy, page 1, item 6 — https://sattacademy.com/board-exams/গণিত-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-MATH-MCQ-07
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Mathematics General
- বিভাগ/প্রশ্ন নম্বর: MCQ / 7
- অধ্যায়: পরিসংখ্যান
- উৎস: Satt Academy, page 1, item 7 — https://sattacademy.com/board-exams/গণিত-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-MATH-MCQ-08
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Mathematics General
- বিভাগ/প্রশ্ন নম্বর: MCQ / 8
- অধ্যায়: সূচক ও লগারিদম
- উৎস: Satt Academy, page 1, item 8 — https://sattacademy.com/board-exams/গণিত-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-MATH-MCQ-09
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Mathematics General
- বিভাগ/প্রশ্ন নম্বর: MCQ / 9
- অধ্যায়: বীজগাণিতিক অনুপাত ও সমানুপাত
- উৎস: Satt Academy, page 1, item 9 — https://sattacademy.com/board-exams/গণিত-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-MATH-MCQ-10
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Mathematics General
- বিভাগ/প্রশ্ন নম্বর: MCQ / 10
- অধ্যায়: বীজগাণিতিক রাশি
- উৎস: Satt Academy, page 1, item 10 — https://sattacademy.com/board-exams/গণিত-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

**সীমাবদ্ধতা:** উৎস-পৃষ্ঠায় ৩০টি MCQ ও ৪৪টি CQ item দেখানো হয়েছে; এখানে প্রথম ১০টি MCQ metadata মাত্র।

## ১০. ২০২৫ ঢাকা বাংলা ১ম ও English 1st: দৃশ্যমান রেকর্ড

### SSC25-DHK-BN1-MCQ-01
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Bangla 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 1
- অধ্যায়/পাঠ: উপন্যাস : কাকতাড়ুয়া
- উৎস: Satt Academy, visible page 1, MCQ item 1 — https://sattacademy.com/board-exams/বাংলা-১ম-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BN1-MCQ-02
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Bangla 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 2
- অধ্যায়/পাঠ: ঝর্ণার গান
- উৎস: Satt Academy, visible page 1, MCQ item 2 — https://sattacademy.com/board-exams/বাংলা-১ম-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BN1-MCQ-03
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Bangla 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 3
- অধ্যায়/পাঠ: অভাগীর স্বর্গ
- উৎস: Satt Academy, visible page 1, MCQ item 3 — https://sattacademy.com/board-exams/বাংলা-১ম-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BN1-MCQ-04
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Bangla 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 4
- অধ্যায়/পাঠ: নাটক : বহিপীর
- উৎস: Satt Academy, visible page 1, MCQ item 4 — https://sattacademy.com/board-exams/বাংলা-১ম-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BN1-MCQ-05
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Bangla 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 5
- অধ্যায়/পাঠ: নাটক : বহিপীর
- উৎস: Satt Academy, visible page 1, MCQ item 5 — https://sattacademy.com/board-exams/বাংলা-১ম-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BN1-MCQ-06
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Bangla 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 6
- অধ্যায়/পাঠ: তোমাকে পাওয়ার জন্যে, হে স্বাধীনতা
- উৎস: Satt Academy, visible page 1, MCQ item 6 — https://sattacademy.com/board-exams/বাংলা-১ম-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BN1-MCQ-07
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Bangla 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 7
- অধ্যায়/পাঠ: একাত্তরের দিনগুলি
- উৎস: Satt Academy, visible page 1, MCQ item 7 — https://sattacademy.com/board-exams/বাংলা-১ম-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BN1-MCQ-08
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Bangla 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 8
- অধ্যায়/পাঠ: উপেক্ষিত শক্তির উদ্বোধন
- উৎস: Satt Academy, visible page 1, MCQ item 8 — https://sattacademy.com/board-exams/বাংলা-১ম-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BN1-CQ-01
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Bangla 1st
- বিভাগ/প্রশ্ন নম্বর: CQ / 1
- অধ্যায়/পাঠ: প্রবাস বন্ধু
- উৎস: Satt Academy, visible page 1, CQ item 1 — https://sattacademy.com/board-exams/বাংলা-১ম-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BN1-CQ-02
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Bangla 1st
- বিভাগ/প্রশ্ন নম্বর: CQ / 2
- অধ্যায়/পাঠ: আমার পরিচয়
- উৎস: Satt Academy, visible page 1, CQ item 2 — https://sattacademy.com/board-exams/বাংলা-১ম-পত্র-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-ENG1-MCQ-01
- সাল/বোর্ড/পত্র: 2025 / Dhaka / English 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 1
- অধ্যায়/পাঠ: Events and Festivals
- উৎস: Satt Academy, visible page 1, MCQ item 1 — https://sattacademy.com/board-exams/english-first-paper-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-ENG1-MCQ-02
- সাল/বোর্ড/পত্র: 2025 / Dhaka / English 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 2
- অধ্যায়/পাঠ: Events and Festivals
- উৎস: Satt Academy, visible page 1, MCQ item 2 — https://sattacademy.com/board-exams/english-first-paper-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-ENG1-MCQ-03
- সাল/বোর্ড/পত্র: 2025 / Dhaka / English 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 3
- অধ্যায়/পাঠ: Events and Festivals
- উৎস: Satt Academy, visible page 1, MCQ item 3 — https://sattacademy.com/board-exams/english-first-paper-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-ENG1-MCQ-04
- সাল/বোর্ড/পত্র: 2025 / Dhaka / English 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 4
- অধ্যায়/পাঠ: Events and Festivals
- উৎস: Satt Academy, visible page 1, MCQ item 4 — https://sattacademy.com/board-exams/english-first-paper-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-ENG1-MCQ-05
- সাল/বোর্ড/পত্র: 2025 / Dhaka / English 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 5
- অধ্যায়/পাঠ: Events and Festivals
- উৎস: Satt Academy, visible page 1, MCQ item 5 — https://sattacademy.com/board-exams/english-first-paper-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-ENG1-MCQ-06
- সাল/বোর্ড/পত্র: 2025 / Dhaka / English 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 6
- অধ্যায়/পাঠ: Events and Festivals
- উৎস: Satt Academy, visible page 1, MCQ item 6 — https://sattacademy.com/board-exams/english-first-paper-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-ENG1-MCQ-07
- সাল/বোর্ড/পত্র: 2025 / Dhaka / English 1st
- বিভাগ/প্রশ্ন নম্বর: MCQ / 7
- অধ্যায়/পাঠ: Events and Festivals
- উৎস: Satt Academy, visible page 1, MCQ item 7 — https://sattacademy.com/board-exams/english-first-paper-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

**সীমাবদ্ধতা:** বাংলা ১মে ৮টি MCQ ও ২টি CQ উপ-প্রশ্ন; English 1st-এ ৭টি MCQ দৃশ্যমান। বাংলা ১ম পৃষ্ঠায় ৩০ MCQ/৫৯ CQ এবং English 1st পৃষ্ঠায় ৭ MCQ/২৬ CQ দেখানো হলেও বাকি CQ/MCQ পূর্ণাঙ্গভাবে অডিট হয়নি।

## ১১. ২০২৫ ঢাকা রসায়ন, জীববিজ্ঞান ও English 2nd: দৃশ্যমান রেকর্ড

### SSC25-DHK-CHEM-MCQ-01
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Chemistry Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 1 / MCQ
- অধ্যায়/কাজের ধরন: পর্যায় সারণি / —
- উৎস-লোকেটর: Satt Academy, page 1, item 1 — https://sattacademy.com/board-exams/রসায়ন-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-CHEM-MCQ-02
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Chemistry Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 2 / MCQ
- অধ্যায়/কাজের ধরন: রসায়ন ও শক্তি / —
- উৎস-লোকেটর: Satt Academy, page 1, item 2 — https://sattacademy.com/board-exams/রসায়ন-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-CHEM-MCQ-03
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Chemistry Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 3 / MCQ
- অধ্যায়/কাজের ধরন: রাসায়নিক বন্ধন / —
- উৎস-লোকেটর: Satt Academy, page 1, item 3 — https://sattacademy.com/board-exams/রসায়ন-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-CHEM-MCQ-04
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Chemistry Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 4 / MCQ
- অধ্যায়/কাজের ধরন: পর্যায় সারণি / —
- উৎস-লোকেটর: Satt Academy, page 1, item 4 — https://sattacademy.com/board-exams/রসায়ন-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-CHEM-MCQ-05
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Chemistry Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 5 / MCQ
- অধ্যায়/কাজের ধরন: এসিড-ক্ষারক সমতা / —
- উৎস-লোকেটর: Satt Academy, page 1, item 5 — https://sattacademy.com/board-exams/রসায়ন-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-CHEM-MCQ-06
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Chemistry Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 6 / MCQ
- অধ্যায়/কাজের ধরন: মোলের ধারণা ও রাসায়নিক গণনা / —
- উৎস-লোকেটর: Satt Academy, page 1, item 6 — https://sattacademy.com/board-exams/রসায়ন-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-CHEM-MCQ-07
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Chemistry Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 7 / MCQ
- অধ্যায়/কাজের ধরন: রাসায়নিক বিক্রিয়া / —
- উৎস-লোকেটর: Satt Academy, page 1, item 7 — https://sattacademy.com/board-exams/রসায়ন-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-CHEM-MCQ-08
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Chemistry Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 8 / MCQ
- অধ্যায়/কাজের ধরন: রসায়ন ও শক্তি / —
- উৎস-লোকেটর: Satt Academy, page 1, item 8 — https://sattacademy.com/board-exams/রসায়ন-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-CHEM-MCQ-09
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Chemistry Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 9 / MCQ
- অধ্যায়/কাজের ধরন: এসিড-ক্ষারক সমতা / —
- উৎস-লোকেটর: Satt Academy, page 1, item 9 — https://sattacademy.com/board-exams/রসায়ন-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-CHEM-MCQ-10
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Chemistry Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 10 / MCQ
- অধ্যায়/কাজের ধরন: খনিজ সম্পদ: জীবাশ্ম / —
- উৎস-লোকেটর: Satt Academy, page 1, item 10 — https://sattacademy.com/board-exams/রসায়ন-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BIO-MCQ-01
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Biology Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 1 / MCQ
- অধ্যায়/কাজের ধরন: জীবনীশক্তি / —
- উৎস-লোকেটর: Satt Academy, page 1, item 1 — https://sattacademy.com/board-exams/জীববিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BIO-MCQ-02
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Biology Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 2 / MCQ
- অধ্যায়/কাজের ধরন: জীবের পরিবেশ / —
- উৎস-লোকেটর: Satt Academy, page 1, item 2 — https://sattacademy.com/board-exams/জীববিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BIO-MCQ-03
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Biology Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 3 / MCQ
- অধ্যায়/কাজের ধরন: রেচন প্রক্রিয়া / —
- উৎস-লোকেটর: Satt Academy, page 1, item 3 — https://sattacademy.com/board-exams/জীববিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BIO-MCQ-04
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Biology Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 4 / MCQ
- অধ্যায়/কাজের ধরন: রেচন প্রক্রিয়া / —
- উৎস-লোকেটর: Satt Academy, page 1, item 4 — https://sattacademy.com/board-exams/জীববিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BIO-MCQ-05
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Biology Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 5 / MCQ
- অধ্যায়/কাজের ধরন: দৃঢ়তা প্রদান ও চলন / —
- উৎস-লোকেটর: Satt Academy, page 1, item 5 — https://sattacademy.com/board-exams/জীববিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BIO-MCQ-06
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Biology Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 6 / MCQ
- অধ্যায়/কাজের ধরন: সমন্বয় / —
- উৎস-লোকেটর: Satt Academy, page 1, item 6 — https://sattacademy.com/board-exams/জীববিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BIO-MCQ-07
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Biology Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 7 / MCQ
- অধ্যায়/কাজের ধরন: জীবের প্রজনন / —
- উৎস-লোকেটর: Satt Academy, page 1, item 7 — https://sattacademy.com/board-exams/জীববিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BIO-MCQ-08
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Biology Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 8 / MCQ
- অধ্যায়/কাজের ধরন: খাদ্য, পুষ্টি এবং পরিপাক / —
- উৎস-লোকেটর: Satt Academy, page 1, item 8 — https://sattacademy.com/board-exams/জীববিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BIO-MCQ-09
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Biology Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 9 / MCQ
- অধ্যায়/কাজের ধরন: গ্যাসীয় বিনিময় / —
- উৎস-লোকেটর: Satt Academy, page 1, item 9 — https://sattacademy.com/board-exams/জীববিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-BIO-MCQ-10
- সাল/বোর্ড/পত্র: 2025 / Dhaka / Biology Theory
- বিভাগ/প্রশ্ন নম্বর/ধরন: MCQ / 10 / MCQ
- অধ্যায়/কাজের ধরন: খাদ্য, পুষ্টি এবং পরিপাক / —
- উৎস-লোকেটর: Satt Academy, page 1, item 10 — https://sattacademy.com/board-exams/জীববিজ্ঞান-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/mcq
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-ENG2-CQ-01
- সাল/বোর্ড/পত্র: 2025 / Dhaka / English 2nd
- বিভাগ/প্রশ্ন নম্বর/ধরন: CQ / 1 / grammar
- অধ্যায়/কাজের ধরন: Grammar and Composition / Gap filling with clues
- উৎস-লোকেটর: Satt Academy, written item 1 — https://sattacademy.com/board-exams/english-2nd-paper-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/written
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-ENG2-CQ-02
- সাল/বোর্ড/পত্র: 2025 / Dhaka / English 2nd
- বিভাগ/প্রশ্ন নম্বর/ধরন: CQ / 2 / grammar
- অধ্যায়/কাজের ধরন: Grammar and Composition / Gap filling with suitable words
- উৎস-লোকেটর: Satt Academy, written item 2 — https://sattacademy.com/board-exams/english-2nd-paper-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/written
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-ENG2-CQ-03
- সাল/বোর্ড/পত্র: 2025 / Dhaka / English 2nd
- বিভাগ/প্রশ্ন নম্বর/ধরন: CQ / 3 / grammar
- অধ্যায়/কাজের ধরন: Grammar and Composition / Making sentences from columns
- উৎস-লোকেটর: Satt Academy, written item 3 — https://sattacademy.com/board-exams/english-2nd-paper-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/written
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-ENG2-CQ-04
- সাল/বোর্ড/পত্র: 2025 / Dhaka / English 2nd
- বিভাগ/প্রশ্ন নম্বর/ধরন: CQ / 4 / grammar
- অধ্যায়/কাজের ধরন: Grammar and Composition / Right form of verbs
- উৎস-লোকেটর: Satt Academy, written item 4 — https://sattacademy.com/board-exams/english-2nd-paper-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/written
- যাচাই: B; উত্তর: pending; সিলেবাস: review

### SSC25-DHK-ENG2-CQ-05
- সাল/বোর্ড/পত্র: 2025 / Dhaka / English 2nd
- বিভাগ/প্রশ্ন নম্বর/ধরন: CQ / 5 / grammar
- অধ্যায়/কাজের ধরন: Grammar and Composition / Narration
- উৎস-লোকেটর: Satt Academy, written item 5 — https://sattacademy.com/board-exams/english-2nd-paper-নবমদশম-শ্রেণি-মাধ্যমিক-ঢাকা-বোর্ড-2025/written
- যাচাই: B; উত্তর: pending; সিলেবাস: review

**সীমাবদ্ধতা:** রসায়ন ও জীববিজ্ঞানে ২৫ MCQ-এর প্রথম ১০টি করে দৃশ্যমান; English 2nd-এ ৩৫টি written item-এর প্রথম ৫টির task type দেখা গেছে। পূর্ণ প্রশ্নপত্র ও মূল scan এখনো বাকি।

**Deduplication safeguard:** `record_id` is the unique occurrence key. The `canonical_question_id` and `duplicate_group_id` fields remain blank until full question stems can be compared. A unique row ID must never be mistaken for proof that a question is unique. No distinct-canonical total is published yet.


## ১৫. ২০২৫ সালের নতুন উদ্ধারকৃত PDF উৎস (৩১ ডিসেম্বর ২০২৬)

নিচের PDF-গুলো সংগ্রহ ও খোলা হয়েছে। এগুলো প্রকাশক/শিক্ষা-আর্কাইভের secondary compilation; মূল শিক্ষা বোর্ডের scan নয়। তাই প্রশ্নের item-level transcription, board/year locator, duplicate check, answer verification এবং primary scan corroboration না হওয়া পর্যন্ত এগুলোকে পূর্ণ ডেটাবেজের verified occurrence হিসেবে গণনা করা হয়নি।

- Physics: [Chancellor Publications — 2025 Board Questions & Solutions (52 pages)](https://chancellorpb.com/wp-content/uploads/2025/07/12.-Physics-Board-Que.-Solution-2025-PDFCP.pdf)
- Chemistry: [Chancellor Publications — 2025 Board Questions & Solutions (60 pages)](https://chancellorpb.com/wp-content/uploads/2025/07/13.-Chemistry-Board-Que.-Solution-2025-PDFCP.pdf)
- Biology: [Chancellor Publications — 2025 Board Questions & Solutions (48 pages)](https://chancellorpb.com/wp-content/uploads/2025/07/14.-Biology-Board.-Que.-Solution-2025-PDFCP.pdf)
- English 1st: [RS Academy — 2025 Board Questions & Solutions (28 pages)](https://rsacademybd.com/wp-content/uploads/2026/01/02-1.-SSC-English-Board-Questions-1st-Papers-1.pdf). এতে ঢাকা, রাজশাহী, কুমিল্লা, যশোর, চট্টগ্রাম, সিলেট, বরিশাল, দিনাজপুর ও ময়মনসিংহ বোর্ডের অংশ দৃশ্যমান।
- General Mathematics: [RS Academy — 2025 Board Questions & Solutions (69 pages)](https://rsacademybd.com/wp-content/uploads/2026/01/03.-Math-Board-Question-Solution.pdf)
- Combined collection: [RS Academy — 2025 Combined Board Question Solutions (134 pages)](https://rsacademybd.com/wp-content/uploads/2026/01/01.-SSC-B.-Q.-Somadhan-2025-QR-1.pdf)

**ডেটাবেজ পরিবর্তন:** নতুন ছয়টি উৎস source-register-এ যোগ হয়েছে। English 1st-এর ৯টি বোর্ডের source availability board-year coverage-এ যোগ হয়েছে; প্রতিটি সারিতে transcribed ও answer-verified সংখ্যা এখনো ০। আগের ৯২টি ledger occurrence অপরিবর্তিত—এগুলো এখনো ২০২৫ সালের আংশিক নমুনা, দশ বছরের পূর্ণ ডেটাবেজ নয়।

বিস্তারিত সংগ্রহ লগ: research/2025-source-recovery-log.md। পরবর্তী ধাপে PDF-গুলোর প্রতিটি পৃষ্ঠা থেকে বোর্ড, প্রশ্ন নম্বর, বিভাগ, অধ্যায় ও প্রশ্নের ধরন আলাদা করে ledger-এ তুলতে হবে। উৎসের পৃষ্ঠা পাওয়া মানেই প্রশ্ন ডেটাবেজে অন্তর্ভুক্ত হয়েছে—এমন নয়।

### ২০২৫ English First Paper — নয় বোর্ডের PDF inventory

RS Academy BD-এর ২৮ পৃষ্ঠার secondary compilation-এ ঢাকা, রাজশাহী, কুমিল্লা, যশোর, চট্টগ্রাম, সিলেট, বরিশাল, দিনাজপুর ও ময়মনসিংহ বোর্ডের অংশের PDF page range এবং দৃশ্যমান reading/writing theme আলাদা inventory-তে রাখা হয়েছে: `data/english1-2025-board-inventory.csv`। এটি ২০২৫ সালের syllabus-ভিত্তিক paper inventory; SSC 2027 pattern-এর সঙ্গে এক করে দেখা যাবে না। 
**২০২৫ সালের এক-বছরের পর্যবেক্ষণ:** মে দিবসের passage ঢাকা ও দিনাজপুরে; ষাট গম্বুজ মসজিদ রাজশাহী ও যশোরে; ড. মুহাম্মদ শহীদুল্লাহর জীবনী ঢাকা ও যশোরে; গ্রিনহাউস গ্যাস/জলবায়ু পরিবর্তনের বিষয় কুমিল্লা ও বরিশালে দেখা গেছে। এগুলো আপাতত topic-level overlap; মূল প্রশ্নের পূর্ণ wording তুলনা না করা পর্যন্ত exact duplicate হিসেবে গণনা করা হয়নি। এক বছরের এই পর্যবেক্ষণকে ১০ বছরের recurrence বা ২০২৭ prediction হিসেবে ব্যবহার করা যাবে না।

এই ধাপে প্রশ্নগুলো ledger-এ transcribe করা হয়নি, তাই নয়টি coverage row-তেই `questions_transcribed=0` বজায় আছে।


| বোর্ড | PDF পৃষ্ঠা | মুদ্রিত পৃষ্ঠা | Q1–2 Seen passage-এর বিষয় |
|---|---:|---:|---|
| ঢাকা | ১–৩ | ১৩৫–১৩৭ | মে দিবস ও শ্রমিকের ৮ ঘণ্টা কর্মদিবস |
| রাজশাহী | ৪–৬ | ১৩৮–১৪০ | ষাট গম্বুজ মসজিদ ও খলিফাতাবাদ |
| কুমিল্লা | ৭–৯ | ১৪১–১৪৩ | জলবায়ু পরিবর্তন ও গ্রিনহাউস গ্যাস |
| যশোর | ১০–১২ | ১৪৪–১৪৬ | ষাট গম্বুজ মসজিদ ও বিশ্ব ঐতিহ্য |
| চট্টগ্রাম | ১৩–১৫ | ১৪৭–১৪৯ | মাদার তেরেসা ও নির্মল হৃদয় |
| সিলেট | ১৬–১৯ | ১৫০–১৫৩ | নবায়নযোগ্য ও অনবায়নযোগ্য শক্তি |
| বরিশাল | ২০–২২ | ১৫৪–১৫৬ | গ্রিনহাউস গ্যাস, জীবাশ্ম জ্বালানি ও বন উজাড় |
| দিনাজপুর | ২৩–২৫ | ১৫৭–১৫৯ | মে দিবস ও শ্রমিকের অধিকার |
| ময়মনসিংহ | ২৬–২৮ | ১৬০–১৬২ | ঈদযাত্রা, শিকড় ও পরিচয় |

 Original board scan cross-check এবং item-level extraction বাকি।

