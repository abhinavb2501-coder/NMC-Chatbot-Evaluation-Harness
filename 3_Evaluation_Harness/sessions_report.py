# -*- coding: utf-8 -*-
"""
Rebuild the Multi-Session Consistency Report from already-scored data
(artifacts/sessions_results.csv + sessions_input.csv) WITHOUT re-running the
judge. Fixes the verdict logic and adds the by-date / by-user breakdowns the
developer requested.

Key corrections vs the first pass:
 * CONSISTENCY is judged primarily by cross-session ANSWER SIMILARITY (does the
   bot say the same thing across users/dates) - not by faithfulness-score spread,
   which is mostly judge noise on near-identical text.
 * CORRECTNESS is reported as a SEPARATE dimension (mean faithfulness).
 * Format "concise" uses a fairer 200-word brief ceiling; brief-length stats shown.
"""
import os
import csv
import numpy as np
import pandas as pd
import config as C
import cited_contexts as CC

RES_CSV = C.WORK_DIR / 'sessions_results.csv'
IN_CSV = C.WORK_DIR / 'sessions_input.csv'
OUT_XLSX = C.REPORTS_DIR / 'NMC Chatbot V3.3 - Multi-Session Consistency Report.xlsx'
CONCISE_MAX = int(os.getenv('RAGAS_CONCISE_MAX_WORDS', '200'))


def consistency(sim):
    return 'CONSISTENT' if sim >= 0.90 else ('MINOR VARIATION' if sim >= 0.82 else 'VARIES')


def correctness_tier(v):
    return 'GOOD' if v >= 0.7 else ('MODERATE' if v >= 0.5 else 'WEAK')


def main():
    res = pd.read_csv(RES_CSV)
    inp = {(r['tc_no'], r['session_id']): r for r in csv.DictReader(open(IN_CSV, encoding='utf-8'))}

    # attach response text + recompute format components (no judge)
    answers, concise, cited = [], [], []
    for _, r in res.iterrows():
        row = inp.get((r['tc_no'], r['session_id']), {})
        brief = (row.get('brief_response') or '').strip()
        ans = (row.get('detailed_response') or '').strip() or brief
        answers.append(ans)
        w = len(brief.split())
        concise.append(bool(brief) and w <= CONCISE_MAX)
        cited.append(bool(CC.URL_RE.search(ans)))
    res['answer_text'] = answers
    res['concise'] = concise
    res['has_citation'] = cited
    res['format_ok'] = res['concise'] & res['has_citation']

    # cross-session answer similarity via embeddings (cheap)
    print(f'Embedding {len(answers)} responses for cross-session similarity...')
    emb = C.get_bedrock_embeddings()
    V = np.array(emb.embed_documents(answers))
    V = V / (np.linalg.norm(V, axis=1, keepdims=True) + 1e-9)
    res['_i'] = range(len(res))

    # per-query aggregation
    agg = []
    for tc, sub in res.groupby('tc_no', sort=False):
        idx = sub['_i'].tolist()
        f = sub['correctness'].astype(float)
        spread = float(f.max() - f.min()) if len(f) > 1 else 0.0
        if len(idx) > 1:
            M = V[idx]
            sims = [float(M[a] @ M[b]) for a in range(len(idx)) for b in range(a + 1, len(idx))]
            sim = float(np.mean(sims))
        else:
            sim = 1.0
        agg.append({
            'tc_no': tc, 'question': sub['question'].iloc[0], 'sessions': len(idx),
            'correctness': f.mean(), 'answers_question': sub['answers_question'].astype(float).mean(),
            'citation_relevance': sub['citation_relevance'].astype(float).mean(),
            'source_accuracy': sub['source_accuracy'].astype(float).mean(skipna=True),
            'format_pass_rate': sub['format_ok'].mean(),
            'response_similarity': sim, 'score_variability': spread,
            'consistency': consistency(sim), 'correctness_level': correctness_tier(f.mean()),
        })
    adf = pd.DataFrame(agg)

    # by-date and by-user slices
    def slice_means(col):
        g = res.groupby(col).agg(
            responses=('correctness', 'size'),
            correctness=('correctness', 'mean'),
            answers_question=('answers_question', 'mean'),
            citation_relevance=('citation_relevance', 'mean'),
            source_accuracy=('source_accuracy', 'mean'),
            format_pass=('format_ok', 'mean'),
        ).reset_index().rename(columns={col: 'group'})
        return g
    by_date = slice_means('time_slot')
    by_user = slice_means('user')

    write_workbook(adf, res, by_date, by_user)
    print(f'Wrote -> {OUT_XLSX}')
    print('\n=== Overall ===')
    for m in ['correctness', 'answers_question', 'citation_relevance', 'source_accuracy', 'format_pass_rate', 'response_similarity']:
        print(f'  {m:<20} {adf[m].dropna().mean():.3f}')
    vc = adf['consistency'].value_counts()
    print('  consistency:', dict(vc))
    briefw = [len((inp.get((r['tc_no'], r['session_id']), {}).get('brief_response') or '').split()) for _, r in res.iterrows()]
    print(f'  brief words: median={int(np.median(briefw))} mean={int(np.mean(briefw))} | <= {CONCISE_MAX}w: {int(np.mean([w<=CONCISE_MAX for w in briefw])*100)}%')


def write_workbook(agg, detail, by_date, by_user):
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    thin = Side(style='thin', color='BFBFBF'); bd = Border(thin, thin, thin, thin)
    NAVY = '1F3864'

    def col(v):
        if pd.isna(v):
            return 'F2F2F2'
        return 'C6EFCE' if v >= 0.8 else ('FFEB9C' if v >= 0.5 else 'FFC7CE')

    def hdr(ws, row, names, w=None):
        for c, n in enumerate(names, 1):
            cell = ws.cell(row, c, n); cell.font = Font(bold=True, color='FFFFFF')
            cell.fill = PatternFill('solid', fgColor=NAVY); cell.border = bd
            cell.alignment = Alignment(wrap_text=True, horizontal='center', vertical='center')
            if w:
                ws.column_dimensions[get_column_letter(c)].width = w[c - 1]

    wb = openpyxl.Workbook()

    # ---- Overview ----
    ov = wb.active; ov.title = 'Overview'
    ov.column_dimensions['A'].width = 34; ov.column_dimensions['B'].width = 16; ov.column_dimensions['C'].width = 60
    t = ov.cell(1, 1, 'NMC Chatbot V3.3 — Multi-Session Validation'); t.font = Font(bold=True, size=14, color=NAVY)
    ov.cell(2, 1, f'{len(detail)} responses · {agg.shape[0]} queries · 3 users × 2 dates (17–18 Jun 2026)').font = Font(italic=True)
    rows = [
        ('Metric', 'Score', 'Meaning'),
        ('Cross-session similarity', agg['response_similarity'].mean(), 'How consistently the bot gives the SAME answer across users/dates (key consistency signal)'),
        ('Response correctness', agg['correctness'].mean(), 'Claims grounded in the bot’s own cited pages (faithfulness)'),
        ('Answers the question', agg['answers_question'].mean(), 'Relevance of the answer to the query'),
        ('Citation relevance', agg['citation_relevance'].mean(), 'Are the cited pages useful (reference-free)'),
        ('Source-document accuracy', agg['source_accuracy'].mean(), 'Share of citations whose document + page exist in the corpus'),
        ('Format pass-rate', agg['format_pass_rate'].mean(), f'Brief is concise (≤{CONCISE_MAX} words) AND cites a source'),
    ]
    r0 = 4
    for i, (a, b, c) in enumerate(rows):
        rr = r0 + i
        if i == 0:
            hdr(ov, rr, [a, b, c]); continue
        ov.cell(rr, 1, a).border = bd
        cell = ov.cell(rr, 2); cell.value = round(b, 3); cell.fill = PatternFill('solid', fgColor=col(b))
        cell.alignment = Alignment(horizontal='center'); cell.border = bd
        ov.cell(rr, 3, c).border = bd; ov.cell(rr, 3).alignment = Alignment(wrap_text=True)
        ov.row_dimensions[rr].height = 30
    vc = agg['consistency'].value_counts().to_dict()
    note = (f"Consistency verdicts: CONSISTENT {vc.get('CONSISTENT',0)}, "
            f"MINOR VARIATION {vc.get('MINOR VARIATION',0)}, VARIES {vc.get('VARIES',0)} (of {len(agg)}). "
            "Verdict is driven by cross-session answer similarity. Correctness is reported separately — "
            "a query can be highly CONSISTENT yet still WEAK on correctness (same answer every time, but with the same factual gap).")
    ov.cell(r0 + len(rows) + 1, 1, note); ov.merge_cells(start_row=r0+len(rows)+1, start_column=1, end_row=r0+len(rows)+1, end_column=3)
    ov.cell(r0 + len(rows) + 1, 1).alignment = Alignment(wrap_text=True); ov.row_dimensions[r0+len(rows)+1].height = 60

    # ---- Per-Query Summary ----
    ws = wb.create_sheet('Per-Query Summary')
    names = ['TC', 'Query', 'Sessions', 'Correctness', 'Answers Q', 'Citation Rel.', 'Source Acc.',
             'Format Pass', 'Resp. Similarity', 'Score Var.', 'Consistency', 'Correctness Level']
    widths = [8, 44, 8, 11, 10, 11, 10, 10, 13, 9, 15, 14]
    hdr(ws, 1, names, widths); ws.row_dimensions[1].height = 30
    keys = ['tc_no', 'question', 'sessions', 'correctness', 'answers_question', 'citation_relevance',
            'source_accuracy', 'format_pass_rate', 'response_similarity', 'score_variability',
            'consistency', 'correctness_level']
    for i, (_, r) in enumerate(agg.iterrows(), 2):
        for c, k in enumerate(keys, 1):
            v = r[k]; cell = ws.cell(i, c); cell.border = bd
            if k in ('correctness', 'answers_question', 'citation_relevance', 'source_accuracy', 'format_pass_rate', 'response_similarity'):
                cell.value = None if pd.isna(v) else round(v, 3); cell.fill = PatternFill('solid', fgColor=col(v))
                cell.alignment = Alignment(horizontal='center')
            elif k == 'score_variability':
                cell.value = round(v, 3); cell.alignment = Alignment(horizontal='center')
            elif k == 'consistency':
                cell.value = v; cell.alignment = Alignment(horizontal='center')
                cell.fill = PatternFill('solid', fgColor={'CONSISTENT': 'C6EFCE', 'MINOR VARIATION': 'FFEB9C', 'VARIES': 'FFC7CE'}[v])
            elif k == 'correctness_level':
                cell.value = v; cell.alignment = Alignment(horizontal='center')
                cell.fill = PatternFill('solid', fgColor={'GOOD': 'C6EFCE', 'MODERATE': 'FFEB9C', 'WEAK': 'FFC7CE'}[v])
            else:
                cell.value = v; cell.alignment = Alignment(wrap_text=(k == 'question'), horizontal='left' if k == 'question' else 'center')
        ws.row_dimensions[i].height = 28
    ws.freeze_panes = 'C2'

    # ---- By Date / By User ----
    cmp = wb.create_sheet('By Date & User')
    cmp.column_dimensions['A'].width = 16
    for c in range(2, 8):
        cmp.column_dimensions[get_column_letter(c)].width = 15
    sub_cols = ['Group', 'Responses', 'Correctness', 'Answers Q', 'Citation Rel.', 'Source Acc.', 'Format Pass']
    rcur = 1
    for title, frame in [('BY DATE (time slot)', by_date), ('BY USER', by_user)]:
        cmp.cell(rcur, 1, title).font = Font(bold=True, color=NAVY); rcur += 1
        hdr(cmp, rcur, sub_cols); rcur += 1
        for _, r in frame.iterrows():
            vals = [r['group'], int(r['responses']), r['correctness'], r['answers_question'],
                    r['citation_relevance'], r['source_accuracy'], r['format_pass']]
            for c, v in enumerate(vals, 1):
                cell = cmp.cell(rcur, c); cell.border = bd
                if isinstance(v, float):
                    cell.value = round(v, 3); cell.fill = PatternFill('solid', fgColor=col(v)); cell.alignment = Alignment(horizontal='center')
                else:
                    cell.value = v; cell.alignment = Alignment(horizontal='center')
            rcur += 1
        rcur += 1

    # ---- Per-Response Detail ----
    ds = wb.create_sheet('Per-Response Detail')
    dcols = ['tc_no', 'question', 'session_id', 'time_slot', 'user', 'correctness',
             'answers_question', 'citation_relevance', 'source_accuracy', 'concise', 'has_citation', 'format_ok']
    hdr(ds, 1, dcols, [9, 40] + [13] * 10)
    for i, (_, r) in enumerate(detail.iterrows(), 2):
        for c, k in enumerate(dcols, 1):
            v = r[k]; cell = ds.cell(i, c); cell.border = bd
            if isinstance(v, (bool, np.bool_)):
                cell.value = 'Y' if v else 'N'
            elif isinstance(v, float) and not pd.isna(v):
                cell.value = round(v, 3)
                if k in ('correctness', 'answers_question', 'citation_relevance', 'source_accuracy'):
                    cell.fill = PatternFill('solid', fgColor=col(v))
            else:
                cell.value = None if (isinstance(v, float) and pd.isna(v)) else v
    ds.freeze_panes = 'C2'

    wb.save(OUT_XLSX)


if __name__ == '__main__':
    main()
