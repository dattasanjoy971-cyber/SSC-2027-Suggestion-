# SSC 2027 Suggestion & Answer Book

**Prepared by: Sanjoy datta** | Bangladesh SSC 2027

এই বইয়ের দুটি বাধ্যতামূলক প্রধান deliverable: **(১) ২০১৬–২০২৫ সালের পূর্ণাঙ্গ প্রশ্ন-ডেটাবেজ** এবং **(২) ওই ডেটাবেজ থেকে গণনা করে তৈরি পূর্ণাঙ্গ ২০২৭ সাজেশন**। একটিকে বাদ দিয়ে অন্যটি চূড়ান্ত হবে না।

## আটটি পত্র
বাংলা ১ম/২য়, English 1st/2nd, সাধারণ গণিত, পদার্থবিজ্ঞান, রসায়ন ও জীববিজ্ঞান।

## বইয়ের গঠন
- `book/00-front-matter.md`: ব্যবহারবিধি, গবেষণার সীমা ও দুই deliverable-এর শর্ত।
- `book/01`–`book/08`: আটটি বিষয়/পত্রের প্রস্তুতি।
- `book/09-complete-practice-volume.md`: অতিরিক্ত অধ্যায়ভিত্তিক অনুশীলন।
- `book/10-full-model-tests.md`: পূর্ণ মডেল টেস্ট।
- `book/11-syllabus-checklist.md`: ২০২৭ সিলেবাস checklist।
- `book/12-decade-question-database.md`: PDF-তে দশ বছরের প্রশ্ন-ডেটাবেজ appendix-এর কাঠামো।
- `book/13-database-derived-complete-suggestion.md`: ওই ডেটাবেজ থেকে পূর্ণাঙ্গ সাজেশন তৈরির নিয়ম ও আউটপুট।
- `book/14-chapter-wise-question-bank.md`: আটটি বিষয়/পত্রের অধ্যায়/পাঠভিত্তিক মৌলিক অনুশীলনী প্রশ্ন ও উত্তর/সমাধান। এগুলো বোর্ডের হুবহু প্রশ্ন নয়; ২০২৭ সিলেবাসের সঙ্গে মিলিয়ে পড়তে হবে।

## মূল ডেটা
- `data/question-ledger.csv`: প্রতিটি প্রশ্ন occurrence-এর source-of-truth ledger; duplicate-ও আলাদা occurrence হিসেবে থাকবে।
- `data/board-year-coverage.csv`: কোন বছর/বোর্ড/পত্রের মূল প্রশ্ন পাওয়া, যাচাই বা অনুপস্থিত—তার matrix।
- `data/source-register.csv`: উৎস তালিকা ও reliability।
- `research/evidence-led-priority-methodology.md`: evidence grade, deduplication ও A/B/C/NE গণনা।

## যাচাইয়ের নীতি
২০১৬–২০২৫-এর প্রশ্নের রেকর্ডে সাল, বোর্ড, বিষয়/পত্র, প্রশ্ন নম্বর, অধ্যায়, প্রশ্নের ধরন এবং উৎস-লোকেটর থাকতে হবে। ২০২০ special, ২০২১ no-regular-compulsory এবং ২০২২ reduced syllabus আলাদা থাকবে। কেবল যাচাইকৃত A/B records recurrence calculation-এ ঢুকবে; index-only বা aggregate counter ঢুকবে না।

**সততা:** ledger এখনো পূর্ণ প্রশ্ন-রেকর্ডে populate হয়নি। তাই পূর্ণ ডেটাবেজ, final recurrence totals বা complete database-derived suggestion এখনো সম্পন্ন বলে দাবি করা হচ্ছে না। কোনো missing question অনুমান করে পূরণ হবে না।

## ৭০–৮০% লক্ষ্য
এটি verified syllabus-practice coverage-এর লক্ষ্য, ভবিষ্যৎ পরীক্ষায় ৭০–৮০% প্রশ্ন common পড়ার নিশ্চয়তা নয়।

## PDF
সফল GitHub Actions build-এর পর:
https://raw.githubusercontent.com/dattasanjoy971-cyber/SSC-2027-Suggestion-/main/dist/SSC_2027_Suggestion_Sanjoy_Datta.pdf

Workflow: https://github.com/dattasanjoy971-cyber/SSC-2027-Suggestion-/actions
