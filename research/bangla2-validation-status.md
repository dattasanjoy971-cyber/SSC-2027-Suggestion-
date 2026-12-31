# SSC 2027 Bangla Second Paper — validation status

**Status as of 31 December 2026: the NCTB 49-chapter chapter-wise bank is now explicitly divided into 980 MCQs and 120 written tasks. Chapters 1–43 each contain 20 four-option MCQs with answers/explanations; chapters 44–49 each contain 20 written questions with model answers. A dedicated GitHub audit passed on the current commit. This confirms structure and counts, not full content accuracy. Complete line-by-line editorial review, exact textbook mapping and independent teacher sign-off remain pending.**

## Confirmed assessment pattern

Primary assessment source: NCTB's revised question structure and marks distribution dated 22 September 2025, effective from SSC 2026 onward. A board-hosted copy of the NCTB attachment is available at:
https://www.barisalboard.gov.bd/webroot/newscorner/dcontroller-3697221928592.pdf

The revised Bangla Second Paper pattern is:
- Paragraph: 10 marks (one of two)
- Letter/application: 10 marks (one of two)
- Summary or gist: 10 marks (one of two)
- Expansion of ideas: 10 marks (one of two)
- News report: 10 marks (one of two)
- Essay/composition: 20 marks (one of three)
- MCQ: 30 questions, 1 mark each. The revised table identifies grammar plus explanation-based items from the composition portion, sentence condensation and proverbs.

The 4 February 2025 general NCTB assessment notice still displays translation in the earlier structure. The 22 September 2025 amendment supersedes that item: translation is removed and its 10 marks are assigned to news reporting. The current bank therefore does not treat translation as a 2027 exam item.

## Current question-bank coverage

File: `book/14-chapter-wise-question-bank.md`

| Topic area | Questions | Answers |
|---|---:|---:|
| ধ্বনি ও বর্ণ | 20 | 20 |
| শব্দ, পদ ও শব্দগঠন | 20 | 20 |
| সন্ধি | 20 | 20 |
| সমাস | 20 | 20 |
| কারক ও বিভক্তি | 20 | 20 |
| বাক্য, বাচ্য ও উক্তি | 20 | 20 |
| বানান, শুদ্ধ প্রয়োগ, বাগধারা ও শব্দার্থ | 20 | 20 |
| নির্মিতি | 20 | 20 |
| **Total** | **160** | **160** |

The first seven sections contain grammar-focused MCQs; the composition section has 20 writing tasks with sample responses across the six assessed written forms. The bank is newly authored model practice, not historical board questions and not recurrence-derived.

## Editorial corrections made during drafting

- Corrected the assessment understanding using the 22 September 2025 NCTB amendment rather than relying on the earlier February 2025 structure alone.
- Removed the obsolete translation task from the 2027 exam-oriented composition set and added news-report practice.
- Replaced incomplete summary prompts with complete source passages and model summaries.
- Clarified direct-to-indirect speech with an explicit speaker/listener context.
- Replaced a non-sandhi example with the genuine sandhi form `মহা + ঋষি = মহর্ষি`.
- Built answer explanations for MCQs rather than listing only answer letters.



## Full NCTB 49-chapter scope — 31 December 2026

A chapter-index cross-check found that the NCTB Class 9–10 Bangla Grammar and Composition textbook has **49 separate chapters**, not eight broad topic clusters. The initial 160-item bank above is useful topic-based practice but does **not** satisfy the project's requirement of 20 questions per textbook chapter.

A separate student-facing file has therefore been started:
- File: `book/15-bangla2-chapter-wise.md`
- All 49 chapters each contain 20 MCQs (980 total). The six composition sections (chapters 44–49) additionally each contain 20 written questions with model answers (120 total). Combined total: 1,100 practice questions.
- All 49 chapter sections are structurally drafted. The dedicated GitHub audit passed on 31 December 2026: 980 four-option MCQs across all 49 chapters plus 120 written tasks across chapters 44–49, with 20 per chapter/section. The workflow also generated the HTML and PDF successfully. Editorial verification, question quality review, exact syllabus mapping and independent teacher review remain pending.
- `scripts/audit_bangla2_49_chapters.py` checks 20 four-option MCQs in every one of the 49 chapters and, in addition, 20 written prompts with non-empty model answers in each of the six composition chapters.
- Both HTML and PDF build scripts now include the new chapter-wise file.

The 49 chapter names are cross-checked against the NCTB Class 9–10 textbook contents index:
https://zntext.com/learn/nctb/c9-10/bangla-grammar

Textbook detail pages consulted for the first four chapters:
- Chapter 1, Language and Bangla Language: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch01
- Chapter 2, Bangla Grammar: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch02
- Chapter 3, Forms and Classification of Bangla Language: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch03
- Chapter 4, Organs of Speech: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch04
- Chapter 5, Sounds and Letters: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch05
- Chapter 6, Vowel Sounds: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch06
- Chapter 7, Consonant Sounds: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch07
- Chapter 8, Pronunciation of Letters: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch08
- Chapter 9, Formation of Words and Parts of Speech: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch09
- Chapter 10, Word Formation with Prefixes: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch10
- Chapter 11, Word Formation with Suffixes: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch11
- Chapter 12, Word Formation through Compounds: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch12
- Chapter 13, Sandhi: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch13
- Chapter 14, Reduplication: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch14
- Chapter 15, Masculine and Feminine Words: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch15
- Chapter 16, Numerical Words: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch16
- Chapter 17, Classification of Words: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch17
- Chapter 18, Nouns: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch18
- Chapter 19, Pronouns: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch19
- Chapter 20, Adjectives: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch20
- Chapter 21, Verbs: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch21
- Chapter 22, Adverbs: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch22
- Chapter 23, Postpositions: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch23
- Chapter 24, Conjunctions: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch24
- Chapter 25, Interjections: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch25
- Chapter 26, Determiners: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch26
- Chapter 27, Number: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch27
- Chapter 28, Inflection: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch28
- Chapter 29, Verb Inflection: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch29
- Chapter 30, Tense: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch30
- Chapter 31, Sentence Parts and Classification: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch31
- Chapter 32, Sentence Phrases: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch32
- Chapter 33, Subject and Predicate: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch33
- Chapter 34, Simple, Complex and Compound Sentences: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch34
- Chapter 35, Case: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch35
- Chapter 36, Voice: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch36
- Chapter 37, Speech: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch37
- Chapter 38, Punctuation: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch38
- Chapter 39, Semantics: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch39
- Chapter 40, Idioms: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch40
- Chapter 41, Synonyms: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch41
- Chapter 42, Antonyms: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch42
- Chapter 43, Word Pairs: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch43
- Chapter 44, Paragraph Writing: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch44
- Chapter 45, Summary and Gist: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch45
- Chapter 46, Idea Elaboration: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch46
- Chapter 47, Letters: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch47
- Chapter 48, News Reports: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch48
- Chapter 49, Essays: https://zntext.com/learn/nctb/c9-10/bangla-grammar/ch49

**Updated drafting status:** 49/49 textbook chapters have 20 question-and-answer items each (980 total). This is a drafting/count status, not a final editorial sign-off. Do not call Bangla Second Paper chapter-wise complete until all 49 chapters are populated and reviewed.

## AI-assisted editorial pass on the initial 160-item topic bank — 31 December 2026

All 160 prompts in `book/14-chapter-wise-question-bank.md` and their answer keys were reread after that eight-topic bank was assembled. This review does not cover all 980 chapter-wise questions in `book/15-bangla2-chapter-wise.md`. This pass checked whether the question stem has one defensible answer, whether the answer follows the stem, whether the example is within secondary-school grammar scope, and whether the composition answer responds to the assigned form.

Corrections and refinements made:
- Changed a non-transformational example (`হিম + আলয়`) in the Sandhi section to the standard sandhi example `মহা + ঋষি = মহর্ষি`.
- Rephrased the Bengali consonant-classification question for `র` to ask the traditional textbook category `অন্তঃস্থ`, rather than mixing articulatory phonetics with school grammar categories.
- Reframed the `দিয়ে` example as an instrumental postposition, not a বিভক্তি.
- Replaced an ambiguous cause/instrument example with the clear `কলম দিয়ে চিঠি লেখে` instrumental relation.
- Added two MCQs that test interpretation of explanatory passages/ideas, alongside sentence-condensation and proverb items.
- Made the five spelling questions identify their target word so the stems are distinct.
- Supplied complete source passages for all three summary/gist exercises; earlier prompts had only incomplete opening fragments.
- Added an explicit speaker/listener context to the indirect-speech question.

The editorial pass did not use a board-paper recurrence database. It is not a substitute for a specialist teacher's review or a line-by-line comparison with the exact NCTB textbook.

## Automated GitHub safeguard

Added `scripts/audit_bangla2_bank.py` and added it to `.github/workflows/build-pdf.yml`. It checks:
- the exact eight section names and their order;
- exactly 20 questions in each section;
- numbering 1–20;
- exactly 20 answer markers;
- unique question titles within each section.

This is a structural check only. It cannot establish that every grammatical classification, example, punctuation form or model response is linguistically perfect.

## Remaining review gates

1. **49-chapter bank:** review all 980 questions and 980 model answers in `book/15-bangla2-chapter-wise.md` against the exact NCTB textbook chapter by chapter; check one defensible answer per MCQ, language, examples, completeness and mark-appropriate depth.
2. **Composition chapters:** independently edit all 20 paragraph, 20 summary/gist, 20 idea-expansion, 20 letter, 20 news-report and 20 essay responses for length, formal structure, register, factual accuracy and task relevance.
3. Recheck each sandhi split, compound classification, case relation, voice conversion and narration conversion against the current textbook; in particular, preserve the current six-case framework including সম্বন্ধ কারক and treat গৌণকর্ম as কর্মকারক.
4. Review spelling, word usage, idiom, sentence condensation and proverb items for standard forms.
5. Compare the final set with any official corrigendum issued after the 22 September 2025 amendment.
6. Obtain an independent Bangla teacher's review before claiming specialist certification.

## Source references

- NCTB 2027 subject-wise assessment and mark distribution, 4 February 2025: https://bkhsl.edu.bd/uploads/file_uploads/ssc_exam_2027.pdf
- NCTB revised Bangla Second Paper structure, 22 September 2025 (board-hosted copy): https://www.barisalboard.gov.bd/webroot/newscorner/dcontroller-3697221928592.pdf
- SSC 2027 Bangla subject/topic cross-check: https://www.shikkhaweb.com/ssc/2027/syllabus/bangla

**Decision:** 49/49 chapters are drafted with 20 items each, but Bangla Second Paper is **not signed off**. The 980-item chapter-wise bank still requires full editorial and answer-quality review. The structural CI audit is not a substitute for that review.


## Composition-length review note — 31 December 2026

The chapter-wise draft now contains all 49 chapter sets, but the writing answers are not all at final examination depth:
- Chapter 44 paragraph samples are written as single-topic paragraphs, generally around the textbook's recommended 10–15 sentences.
- Chapter 45 contains 15 original prose-summary tasks and 5 original poetry-gist tasks with concise model answers.
- Chapter 46 contains 20 idea-expansion answers in approximately 10–12 sentences each.
- Chapter 47 contains 20 model letters/applications/invitations.
- Chapter 48 contains 20 sample news reports with headline, reporter, place and date fields.
- Chapter 49's 20 essay answers have been expanded from very short drafts to structured essays of roughly 250–330 words, with introduction, body sections and conclusion. **This is still shorter than the NCTB textbook's guidance that an SSC-level essay may be around 1,000 words.** Therefore chapter 49 needs further expansion before final sign-off.

This is an explicit outstanding editorial item; 49/49 chapter counts must not be confused with 49/49 chapters being fully exam-ready.


## Additional textbook-alignment correction

The initial grouped case-practice bank in `book/14-chapter-wise-question-bank.md` was corrected to follow the current NCTB six-case framework: কর্তা, কর্ম, করণ, অপাদান, অধিকরণ and সম্বন্ধ. In this framework, গৌণকর্ম is treated under কর্মকারক; earlier answers that called the recipient in “ভিক্ষুককে ভিক্ষা দাও”, “শিশুকে দুধ দাও” and “শিক্ষক ছাত্রদের পুরস্কার দিলেন” a separate সম্প্রদান কারক were revised. The earlier statement that সম্বন্ধ পদ is not a কারক was also corrected to সম্বন্ধ কারক, consistent with the current textbook chapter.
