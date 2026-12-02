# NMC AI Chatbot — Version 3.3 Evaluation Report

**Prepared for:** Development Team & Management  
**Evaluation type:** Automated answer-quality check (RAGAS) on AWS Bedrock  
**Questions tested:** 32 official NMC test questions (the same queries used in the V3.1 / V3.2 testing sheets)

---

## 1. In one paragraph

We automatically graded the chatbot's answers to **32 official questions**. For each answer, software checked whether the chatbot **stuck to the government documents it actually cited**, whether it **answered the question that was asked**, and whether it **pulled up the right documents**. Of the 32 questions, **25 are real information questions** and **7 were questions the chatbot correctly declined** (they ask about rules that no longer apply). On the 25 real questions, **17 of 25 (68%) performed acceptably or well**, and **8 need developer attention** because the chatbot stated things its own cited pages do not clearly support.

## 2. What we measured (in plain English)

| What it checks | Plain-English meaning | Score (real questions) | |
|---|---|---|---|
| **Faithfulness** | Does the chatbot stick to its sources and avoid making things up? | **58%** | 🟡 |
| **Answer Relevancy** | Does it actually answer the question that was asked? | **58%** | 🟡 |
| **Document Precision** | Does it bring up the right documents? | **41%** | 🔴 |

> Scores are shown as a percentage from 0–100%. 🟢 80%+ good · 🟡 50–79% acceptable · 🔴 below 50% needs attention.

## 3. Overall scorecard

| Group of questions | Count | Faithfulness | Answers the question | Right documents |
|---|---|---|---|---|
| **Real information questions** | 25 | 58% 🟡 | 58% 🟡 | 41% 🔴 |
| Correctly-declined questions | 7 | (not applicable — see §6) | | |

Breakdown of the **25 real questions** by faithfulness:

- 🟢 **5 answered well** (80%+ faithful to sources)
- 🟡 **12 acceptable** (50–79%)
- 🔴 **8 need attention** (below 50%)

## 4. What is working well

These answers stayed closely tied to the cited government documents:

| Question | Faithfulness |
|---|---|
| TC-Q31 — What is clerkship fee | 96% 🟢 |
| TC-Q28 — How do I submit my grievance | 95% 🟢 |
| TC-Q7 — What are the key requirements that a medical institution must fulfill  | 94% 🟢 |
| TC-Q18 — What procedures must medical colleges and competent authorities follow | 87% 🟢 |
| TC-Q2 — What qualifies as "ragging" and what are the penalties? | 85% 🟢 |

## 5. What needs developer attention

On these **8 questions**, the chatbot made statements that its **own cited pages do not clearly support** — i.e. the wording, figures, dates, or document may not match the source. These are the priority items to review:

| Priority | Question | Faithfulness | What to check |
|---|---|---|---|
| 1 | TC-Q3 — How do I renew the Letter of Permission for MBBS admiss | 0% 🔴 | Renewal-of-permission details vs. the cited notice/regulation |
| 2 | TC-Q25 — what is the requirement to establish a 100 seat MBBS co | 12% 🔴 | Numbers/criteria for a 100-seat college vs. cited pages |
| 3 | TC-Q6 — Are the Online applications for Establishment of New Me | 13% 🔴 | Application dates/deadlines vs. the cited public notice |
| 4 | TC-Q21 — What are the staff requirements for Establishment of Ne | 16% 🔴 | Staff/faculty requirement figures vs. cited MSR pages |
| 5 | TC-Q23 — Who is the Current Secretary of the National Medical Co | 27% 🔴 | Current Secretary name/source — verify the cited member list |
| 6 | TC-Q29 — Is NExT applicable | 29% 🔴 | Whether NExT is applicable — wording vs. cited notice |
| 7 | TC-Q30 — Stipend rules for foreign medical gradutes | 37% 🔴 | Stipend rules for foreign graduates vs. cited circular |
| 8 | TC-Q22 — AEBAS references in MSR 2023 | 40% 🔴 | AEBAS references in MSR-2023 vs. cited pages |

> Note: a low score here flags a **possible** mismatch for a human to verify — it is an automated pointer, not a confirmed error. Each should be checked against the cited document.

## 6. Questions the chatbot correctly declined (this is good)

7 of the test questions ask about rules/bodies that **no longer apply** (e.g. the old Medical Council of India, repealed Acts, committees replaced under the NMC Act 2019). The chatbot correctly responded that these are not applicable, instead of inventing an answer. The automated tool scores these low **by design** (there is no document to "stick to" when correctly refusing), so **they are excluded from the quality scores above** and should not be read as failures.

Questions in this group: TC-Q8, TC-Q14, TC-Q15, TC-Q16, TC-Q19, TC-Q24, TC-Q32.

## 7. How to read these results (important)

- The scores measure **whether answers match their cited sources**, not whether the writing is polished. A low score means *please verify the facts against the source*, not necessarily "the answer is wrong".
- Faithfulness is checked against **the very documents and pages the chatbot itself cited** (148 of 155 cited pages were located in the document library), so it directly targets the citation-accuracy issues raised in earlier testing (wrong document, outdated clause, wrong date).
- The grading is done by an AI model (Claude on AWS Bedrock). It is consistent and fast, but like any automated check it can occasionally be over- or under-strict; the flagged items in §5 are the ones worth a quick human look.

## 8. Recommended next steps

1. **Developers:** review the 8 flagged questions in §5 against their cited source pages and correct any wording, figure, date, or document mismatches.
2. **Re-test after fixes:** the evaluation is fully automated and repeatable — paste the new answers and re-run to confirm the flagged scores improve.
3. **Management:** the chatbot handles the majority of real questions acceptably and correctly declines obsolete ones; the main open risk is **citation accuracy on a handful of questions**, which is being tracked and is fixable.

---

*Supporting detail (per-question scores, colour-coded) is in the workbook "National Medical Commission (NMC) – AI Chatbot Testing V 3.3 (RAGAS Scores).xlsx".*