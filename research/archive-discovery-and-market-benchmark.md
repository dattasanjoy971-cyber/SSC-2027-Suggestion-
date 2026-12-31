# ২০১৬–২০২৫ প্রশ্নপত্র: নতুন উৎস-আবিষ্কার ও সংগ্রহ পরিকল্পনা

এই নথি প্রশ্নপত্রের অস্তিত্ব/আর্কাইভের সূচি শনাক্ত করে; এটি নিজে প্রশ্নের পূর্ণ ট্রান্সক্রিপশন বা পুনরাবৃত্তির গণনা নয়। প্রতিটি ফাইল সংগ্রহের পর `data/question-ledger.csv`-এ প্রশ্নভিত্তিক রেকর্ড যোগ করতে হবে।

## উচ্চ-মূল্যের উন্মুক্ত আর্কাইভ
| উৎস | দৃশ্যমান কভারেজ | কীভাবে ব্যবহার হবে | সীমাবদ্ধতা |
|---|---|---|---|
| [Proyash All Board SSC archive](https://proyash.study/past-questions/ssc/all-board) | সাইটে ২০১৫–২০২৫-এর ২৫০৪ MCQ দাবি; ২০১৮-তে আটটি মূল বিষয়/পত্রের তালিকা দেখা যায় | বিষয়/সাল ধরে item-level প্রশ্ন আহরণ; মূল প্রশ্নের সঙ্গে মিলিয়ে Grade B/A | aggregate counter নিজে প্রশ্নের সংখ্যা/unique count নয়; কিছু কনটেন্ট লগইন-নির্ভর |
| [Proyash Dhaka Board archive](https://proyash.study/past-questions/ssc/dhaka-board) | সাইটে ২০১৫–২০২৫-এর ৬৩২৫ MCQ দাবি; বছর ও বিষয় সূচি | ঢাকা বোর্ডের discovery ও sample extraction | সব প্রশ্নের পূর্ণ পাঠ/উৎস স্ক্যান উন্মুক্ত নয় |
| [TeachingBD 2016–2019 archive](https://teachingbd24.com/ssc-board-question-archives/) | ২০১৬, ২০১৭, ২০১৮ বাংলা/ইংরেজি ভার্সন এবং ২০১৯ all-board archive link | মূল PDF বা scan link উদ্ধার; বোর্ড-সাল অনুযায়ী ফাইল সংরক্ষণ | index page; প্রত্যেক link-এর ফাইল আলাদা যাচাই প্রয়োজন |
| [TeachingBD 2017 subject index](https://teachingbd24.com/ssc-board-bv-subjects-board-question-2017/) | বাংলা ১ম/২য়, English 2nd, গণিত, পদার্থ, রসায়ন, জীববিজ্ঞানসহ বিষয় তালিকা | subject coverage map | ইংরেজি ১মের একটি লেবেলে ২০১৬ লেখা—সম্ভাব্য typo; মূল ফাইল যাচাই ছাড়া ব্যবহার নয় |
| [TeachingBD 2019 subject index](https://teachingbd24.com/ssc-all-board-bv-all-subjects-board-question-2019/) | all-board subject links | ২০১৯ প্রশ্নপত্র উদ্ধার | scan/page-level provenance প্রয়োজন |
| [Elzone English papers](https://elzonebd.com/boardquestionssc.html) | English 1st/2nd-এর ২০১৯ ও ২০২০-তে নয়টি সাধারণ বোর্ডের লিংক | English paper OCR/transcription ও dedup | third-party archive; source scan ও completeness যাচাই প্রয়োজন |
| [Elzone first-paper index](https://elzonebd.com/boardquestionsscfirst.html) | ২০১৯/২০২০ all-board first-paper index | English 1st coverage | index presence ≠ verified question |
| [Open University SSC textbook directory](https://www.ebookbou.edu.bd/Books/Text/OS/SSC/) | SSC textbook PDFs এবং ২০২২/২০২৪/২০২৫/২০২৬ সালের কিছু বই | ২০২৭ chapter mapping ও terminology cross-check | এটি past board-question archive নয় |

## ২০২১ ও বিশেষ সিলেবাসের নিয়ম
- ২০২১-এ নিয়মিত বাধ্যতামূলক বাংলা/ইংরেজি দ্বিতীয় পত্রের পূর্ণ বোর্ড পরীক্ষা হয়েছিল ধরে প্রশ্ন যোগ করা যাবে না। archive label থাকলে paper identity, exam type এবং source যাচাই করতে হবে।
- ২০২০ ও ২০২২-কে আলাদা exam-regime tag দিতে হবে; স্বাভাবিক full-syllabus recurrence denominator-এ সরাসরি মেশানো যাবে না।
- স্কুল/কলেজ test, coaching model test এবং commercial suggestion আলাদা dataset।

## বাজারের প্রকাশ্য নমুনা
- [Panjeree SSC 2027 Test Papers Made Easy catalogue sample description](https://www.pbs.com.bd/book/2207008/panjeree-finance-and-banking-ssc-2027-test-papers-made-easy-question-answer-paper-english-version): প্রকাশ্য বিবরণে previous board questions, renowned school test papers, exclusive model tests ও MCQ explanations-এর কথা বলা হয়েছে। এটি প্রকাশকের/বিক্রেতার বর্ণনা; স্বাধীনভাবে যাচাইকৃত prediction accuracy নয়।
- Lecture ও QNA-র ক্ষেত্রে কেবল প্রকাশ্য catalogue/sample/preview পাওয়া গেলে edition, subject, contents ও sample pages রেকর্ড করতে হবে। পূর্ণ বইয়ের অপ্রকাশ্য কনটেন্ট অনুমান করা যাবে না।

## সংগ্রহের অগ্রাধিকার
1. প্রথমে ২০১৬–২০২৫-এর আটটি বিষয়/পত্রের বোর্ড-সাল matrix তৈরি।
2. TeachingBD/Elzone থেকে downloadable scan/PDF link উদ্ধার করে file hash, page count ও metadata সংরক্ষণ।
3. Proyash/Satt/Somadhan-এ প্রশ্নের দৃশ্যমান পাঠ থাকলে কেবল source-grade অনুযায়ী রেকর্ড।
4. প্রতিটি paper থেকে question number ধরে ledger entry; image/PDF page locator আবশ্যক।
5. duplicate groups ও chapter map দ্বিতীয়বার যাচাই।
