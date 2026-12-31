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
