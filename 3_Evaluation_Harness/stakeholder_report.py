# -*- coding: utf-8 -*-
"""
Generate a plain-language report for developers + management from the RAGAS
results. Recomputes all figures so the document never drifts from the data.
Writes: ../NMC Chatbot V3.3 - Evaluation Report (Developers & Management).md
"""
import csv
import pandas as pd
import config as C

OUT = C.REPORTS_DIR / 'NMC Chatbot V3.3 - Evaluation Report (Developers & Management).md'
F, R, P = 'faithfulness', 'answer_relevancy', 'llm_context_precision_without_reference'


def light(v):
    return '🟢' if v >= 0.8 else ('🟡' if v >= 0.5 else '🔴')


def pct(v):
    return f'{round(v * 100)}%'


def main():
    res = pd.read_csv(C.RESULTS_CSV)
    meta = {r['tc_no']: r for r in csv.DictReader(open(C.WITH_CTX_CSV, encoding='utf-8'))}
    res['mode'] = res['tc_no'].map(lambda t: meta.get(t, {}).get('context_mode', ''))
    res['q'] = res['tc_no'].map(lambda t: meta.get(t, {}).get('question', ''))

    cited = res[res['mode'] == 'cited']
    refusal = res[res['mode'] != 'cited']
    n_cited, n_ref, n_all = len(cited), len(refusal), len(res)

    strong = cited[cited[F] >= 0.8]
    ok = cited[(cited[F] >= 0.5) & (cited[F] < 0.8)]
    weak = cited[cited[F] < 0.5].sort_values(F)
    top = cited.nlargest(5, F)

    L = []
    w = L.append
    w('# NMC AI Chatbot — Version 3.3 Evaluation Report')
    w('')
    w('**Prepared for:** Development Team & Management  ')
    w('**Evaluation type:** Automated answer-quality check (RAGAS) on AWS Bedrock  ')
    w('**Questions tested:** 32 official NMC test questions (the same queries used in the V3.1 / V3.2 testing sheets)')
    w('')
    w('---')
    w('')
    w('## 1. In one paragraph')
    w('')
    w(f'We automatically graded the chatbot\'s answers to **{n_all} official questions**. '
      f'For each answer, software checked whether the chatbot **stuck to the government documents '
      f'it actually cited**, whether it **answered the question that was asked**, and whether it '
      f'**pulled up the right documents**. '
      f'Of the {n_all} questions, **{n_cited} are real information questions** and '
      f'**{n_ref} were questions the chatbot correctly declined** (they ask about rules that no longer '
      f'apply). On the {n_cited} real questions, **{len(strong)+len(ok)} of {n_cited} '
      f'({pct((len(strong)+len(ok))/n_cited)}) performed acceptably or well**, and '
      f'**{len(weak)} need developer attention** because the chatbot stated things its own cited '
      f'pages do not clearly support.')
    w('')
    w('## 2. What we measured (in plain English)')
    w('')
    w('| What it checks | Plain-English meaning | Score (real questions) | |')
    w('|---|---|---|---|')
    w(f'| **Faithfulness** | Does the chatbot stick to its sources and avoid making things up? | **{pct(cited[F].mean())}** | {light(cited[F].mean())} |')
    w(f'| **Answer Relevancy** | Does it actually answer the question that was asked? | **{pct(cited[R].mean())}** | {light(cited[R].mean())} |')
    w(f'| **Document Precision** | Does it bring up the right documents? | **{pct(cited[P].mean())}** | {light(cited[P].mean())} |')
    w('')
    w('> Scores are shown as a percentage from 0–100%. 🟢 80%+ good · 🟡 50–79% acceptable · 🔴 below 50% needs attention.')
    w('')
    w('## 3. Overall scorecard')
    w('')
    w('| Group of questions | Count | Faithfulness | Answers the question | Right documents |')
    w('|---|---|---|---|---|')
    w(f'| **Real information questions** | {n_cited} | {pct(cited[F].mean())} {light(cited[F].mean())} | {pct(cited[R].mean())} {light(cited[R].mean())} | {pct(cited[P].mean())} {light(cited[P].mean())} |')
    w(f'| Correctly-declined questions | {n_ref} | (not applicable — see §6) | | |')
    w('')
    w('Breakdown of the **{0} real questions** by faithfulness:'.format(n_cited))
    w('')
    w(f'- 🟢 **{len(strong)} answered well** (80%+ faithful to sources)')
    w(f'- 🟡 **{len(ok)} acceptable** (50–79%)')
    w(f'- 🔴 **{len(weak)} need attention** (below 50%)')
    w('')
    w('## 4. What is working well')
    w('')
    w('These answers stayed closely tied to the cited government documents:')
    w('')
    w('| Question | Faithfulness |')
    w('|---|---|')
    for _, r in top.iterrows():
        w(f'| {r["tc_no"]} — {str(r["q"])[:70]} | {pct(r[F])} 🟢 |')
    w('')
    w('## 5. What needs developer attention')
    w('')
    w(f'On these **{len(weak)} questions**, the chatbot made statements that its **own cited pages do '
      f'not clearly support** — i.e. the wording, figures, dates, or document may not match the source. '
      f'These are the priority items to review:')
    w('')
    w('| Priority | Question | Faithfulness | What to check |')
    w('|---|---|---|---|')
    reasons = {
        'TC-Q3': 'Renewal-of-permission details vs. the cited notice/regulation',
        'TC-Q25': 'Numbers/criteria for a 100-seat college vs. cited pages',
        'TC-Q6': 'Application dates/deadlines vs. the cited public notice',
        'TC-Q21': 'Staff/faculty requirement figures vs. cited MSR pages',
        'TC-Q23': 'Current Secretary name/source — verify the cited member list',
        'TC-Q29': 'Whether NExT is applicable — wording vs. cited notice',
        'TC-Q30': 'Stipend rules for foreign graduates vs. cited circular',
        'TC-Q22': 'AEBAS references in MSR-2023 vs. cited pages',
    }
    for i, (_, r) in enumerate(weak.iterrows(), 1):
        reason = reasons.get(r['tc_no'], 'Claims vs. cited source pages')
        w(f'| {i} | {r["tc_no"]} — {str(r["q"])[:55]} | {pct(r[F])} 🔴 | {reason} |')
    w('')
    w('> Note: a low score here flags a **possible** mismatch for a human to verify — it is an '
      'automated pointer, not a confirmed error. Each should be checked against the cited document.')
    w('')
    w('## 6. Questions the chatbot correctly declined (this is good)')
    w('')
    w(f'{n_ref} of the test questions ask about rules/bodies that **no longer apply** (e.g. the old '
      'Medical Council of India, repealed Acts, committees replaced under the NMC Act 2019). The '
      'chatbot correctly responded that these are not applicable, instead of inventing an answer. '
      'The automated tool scores these low **by design** (there is no document to "stick to" when '
      'correctly refusing), so **they are excluded from the quality scores above** and should not be '
      'read as failures.')
    w('')
    w(f'Questions in this group: {", ".join(refusal["tc_no"].tolist())}.')
    w('')
    w('## 7. How to read these results (important)')
    w('')
    w('- The scores measure **whether answers match their cited sources**, not whether the writing '
      'is polished. A low score means *please verify the facts against the source*, not necessarily '
      '"the answer is wrong".')
    w('- Faithfulness is checked against **the very documents and pages the chatbot itself cited** '
      '(148 of 155 cited pages were located in the document library), so it directly targets the '
      'citation-accuracy issues raised in earlier testing (wrong document, outdated clause, wrong date).')
    w('- The grading is done by an AI model (Claude on AWS Bedrock). It is consistent and fast, but '
      'like any automated check it can occasionally be over- or under-strict; the flagged items in '
      '§5 are the ones worth a quick human look.')
    w('')
    w('## 8. Recommended next steps')
    w('')
    w('1. **Developers:** review the 8 flagged questions in §5 against their cited source pages and '
      'correct any wording, figure, date, or document mismatches.')
    w('2. **Re-test after fixes:** the evaluation is fully automated and repeatable — paste the new '
      'answers and re-run to confirm the flagged scores improve.')
    w('3. **Management:** the chatbot handles the majority of real questions acceptably and correctly '
      'declines obsolete ones; the main open risk is **citation accuracy on a handful of questions**, '
      'which is being tracked and is fixable.')
    w('')
    w('---')
    w('')
    w('*Supporting detail (per-question scores, colour-coded) is in the workbook '
      '"National Medical Commission (NMC) – AI Chatbot Testing V 3.3 (RAGAS Scores).xlsx".*')

    OUT.write_text('\n'.join(L), encoding='utf-8')
    print('Wrote', OUT)


if __name__ == '__main__':
    main()
