# ২০১৬–২০২৫ ডেটাবেজ-নির্ভর পূর্ণাঙ্গ SSC ২০২৭ সাজেশন

## মূল শর্ত
এই সাজেশনটি আলাদা করে অনুমাননির্ভর প্রশ্নতালিকা হবে না। `data/question-ledger.csv`-এ সংরক্ষিত ২০১৬–২০২৫ বোর্ড প্রশ্নের যাচাইকৃত রেকর্ড থেকে হিসাব করে তৈরি হবে। একই ডেটাবেজের সঙ্গে ২০২৭ পূর্ণ সিলেবাস crosswalk করে প্রতিটি অধ্যায়/শিখনফলকে কভার করা হবে।

## আটটি পত্রে বাধ্যতামূলক আউটপুট
- বাংলা ১ম ও ২য়
- English 1st ও 2nd
- সাধারণ গণিত
- পদার্থবিজ্ঞান
- রসায়ন
- জীববিজ্ঞান

প্রতিটি পত্রে MCQ, সংক্ষিপ্ত, CQ/সৃজনশীল, numerical (যেখানে প্রযোজ্য), grammar, reading, writing, practical/diagram আলাদা থাকবে।

## প্রতিটি অধ্যায়ের সাজেশন কার্ড
প্রতিটি অধ্যায়ের জন্য প্রকাশ করতে হবে:
- Priority: A/B/C/NE;
- study-priority score (০–১০০), যদি coverage threshold পূরণ হয়;
- প্রশ্ন occurrence count এবং distinct canonical question count;
- কোন কোন বছর ও বোর্ডে প্রশ্ন পাওয়া গেছে;
- প্রশ্নের ধরনভিত্তিক বিভাজন;
- evidence grade ও audited-paper denominator;
- ২০২৭ syllabus match;
- নির্বাচিত প্রশ্ন/প্রশ্নের ধরন এবং পূর্ণ উত্তর/সমাধান;
- অনুরূপ দক্ষতার জন্য মৌলিক অতিরিক্ত অনুশীলন, স্পষ্টভাবে “নতুন অনুশীলন” হিসেবে চিহ্নিত।

## প্রশ্ন বাছাইয়ের গণনা
মূল recurrence: কেবল Grade A/B এবং regular full-syllabus sessions। ২০২০ special, ২০২১ no-regular-compulsory এবং ২০২২ reduced syllabus পৃথক সহায়ক বিভাগে থাকবে। Chapter score methodology-এর 40% year coverage, 25% board spread, 20% question density, 15% recent signal; score-এর পাশে raw numerator/denominator বাধ্যতামূলক। পর্যাপ্ত paper coverage না থাকলে NE (not enough evidence) দেখাতে হবে।

## উত্তর ও সমাধানের মান
- MCQ: সঠিক উত্তর ও সংক্ষিপ্ত যুক্তি।
- সংক্ষিপ্ত: পরীক্ষার উপযোগী পূর্ণাঙ্গ উত্তর।
- CQ: উদ্দীপক, ক/খ/গ/ঘ-এর কাঠামো, নম্বর অনুযায়ী উত্তর।
- Numerical: প্রদত্ত, সূত্র, বসানো, একক ও চূড়ান্ত ফল; স্বাধীন পুনর্গণনা।
- Grammar/reading/writing: নিয়ম, ব্যাখ্যা ও নমুনা উত্তর।
- Practical/diagram: প্রয়োজনীয় চিত্র, লেবেল, পর্যবেক্ষণ ও সতর্কতা।

## ৭০–৮০% প্রস্তুতি লক্ষ্য
প্রতিটি ২০২৭ syllabus learning outcome/subtopic-এর কত শতাংশে অন্তত একটি যাচাইকৃত প্রশ্ন ও যাচাইকৃত উত্তর রয়েছে, তা গণনা করে প্রকাশ করতে হবে। লক্ষ্য ৭০–৮০% বা তার বেশি verified practice coverage। এটি ভবিষ্যৎ বোর্ড পরীক্ষায় একই শতাংশ প্রশ্ন কমন পড়ার দাবি নয়।

## বর্তমান অবস্থা ও completion gate
এটি চূড়ান্ত সাজেশনের নির্দিষ্ট প্রকাশনা-নকশা। question ledger-এ পূর্ণ দশ বছরের রেকর্ড না আসা পর্যন্ত A/B/C ফলাফল ও সাজেশনকে পূর্ণাঙ্গ বলা যাবে না। পূর্ণতা ঘোষণা করার আগে:
1. প্রতিটি target paper cell-এর source/absence status নথিভুক্ত;
2. মূল প্রশ্নের transcription এবং year/board attribution যাচাই;
3. duplicate/near-duplicate review;
4. ২০২৭ syllabus chapter mapping;
5. answer verification;
6. recurrence calculation ও independent spot-check;
7. PDF-তে ডেটাবেজ appendix এবং database-derived suggestion দুটোই build ও verify।

## ৭. ডেটাবেজ থেকে পাওয়া প্রথম বর্ণনামূলক ফল (চূড়ান্ত সাজেশন নয়)

বর্তমান ledger-এ ২০২৫ সালের বাংলা ২য় পত্রের তিন বোর্ডের ৩০টি MCQ metadata record রয়েছে। প্রতিটি বোর্ডে প্রথম ১০টি দৃশ্যমান প্রশ্ন মাত্র; তিনটি পৃষ্ঠারই পরের প্রশ্নগুলো লগইন-সীমাবদ্ধ। এই ছোট, অসম্পূর্ণ নমুনা থেকে কেবল দৃশ্যমান chapter-tag-এর বর্ণনামূলক count দেখানো হচ্ছে—এটি দশ বছরের recurrence নয়, probability নয়, এবং A/B/C priority-ও নয়।

### বোর্ডভিত্তিক দৃশ্যমান chapter-tag count

| বোর্ড | অধ্যায়/ট্যাগ | দৃশ্যমান occurrence |
|---|---|---:|
| Mymensingh | বাংলা ভাষার রীতি ও বিভাজন | 2 |
| Jessore | ধ্বনি ও বর্ণ | 2 |
| Dhaka | বাচ্য | 1 |
| Dhaka | যতিচিহ্ন | 1 |
| Dhaka | বাগধারা | 1 |
| Dhaka | প্রতিশব্দ | 1 |
| Dhaka | বিপরীত শব্দ | 1 |
| Dhaka | ধ্বনি ও বর্ণ | 1 |
| Dhaka | সন্ধি | 1 |
| Dhaka | সমাস প্রক্রিয়ায় শব্দ গঠন | 1 |
| Dhaka | প্রত্যয় দিয়ে শব্দ গঠন | 1 |
| Dhaka | উপসর্গ দিয়ে শব্দ গঠন | 1 |
| Mymensingh | বাগযন্ত্র | 1 |
| Mymensingh | প্রতিশব্দ | 1 |
| Mymensingh | স্বরধ্বনি | 1 |
| Mymensingh | সর্বনাম | 1 |
| Mymensingh | বিশেষণ | 1 |
| Mymensingh | সরল, জটিল ও যৌগিক বাক্য | 1 |
| Mymensingh | ক্রিয়াবিশেষণ | 1 |
| Mymensingh | যোজক | 1 |
| Jessore | বাগযন্ত্র | 1 |
| Jessore | ধ্বনি ও বর্ণ / স্বরধ্বনি | 1 |
| Jessore | শব্দদ্বিত্ব | 1 |
| Jessore | বিশেষণ | 1 |
| Jessore | বর্ণের উচ্চারণ | 1 |
| Jessore | অনুসর্গ | 1 |
| Jessore | উপসর্গ দিয়ে শব্দ গঠন | 1 |
| Jessore | প্রত্যয় দিয়ে শব্দ গঠন | 1 |

### এই নমুনা থেকে এখনই যা বলা যায়
- তিন বোর্ডের ৩০টি দৃশ্যমান প্রশ্নই MCQ; তাই এই নমুনা দিয়ে লিখিত/CQ বা পূর্ণ পত্রের অনুপাত নির্ণয় করা যাবে না।
- একই বা কাছাকাছি অধ্যায়-ট্যাগ বিভিন্ন বোর্ডে এসেছে; কিন্তু একই প্রশ্নের duplicate হিসেবে গণনার আগে প্রশ্নের stem/উদ্দেশ্য তুলনা করতে হবে।
- বাকি ২০টি MCQ/বোর্ড, লিখিত অংশ, অন্যান্য বছর এবং অন্যান্য বিষয় সংগ্রহ না হওয়া পর্যন্ত পূর্ণাঙ্গ সাজেশন বা অধ্যায়-প্রাধান্য প্রকাশ স্থগিত থাকবে।

### পরবর্তী পূর্ণাঙ্গ সাজেশনের বাধ্যতামূলক ধাপ
প্রতিটি বোর্ড-বছর-পত্রের সম্পূর্ণ প্রশ্ন সংগ্রহ → occurrence ledger পূরণ → exact/near duplicate group → ২০২৭ syllabus mapping → উত্তর যাচাই → coverage denominator স্থির → recurrence ও study-priority হিসাব → তারপর A/B/C/NE এবং প্রশ্নসহ সমাধান প্রকাশ।
