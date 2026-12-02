# -*- coding: utf-8 -*-
"""
Build the final, interpretable RAGAS scores workbook from existing artifacts
(no judge calls). Merges context_mode, flags refusal/fallback rows, splits the
summary into citation-grounded vs refusal, and lists low-grounding rows as
candidate citation defects.
"""
import csv
import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import config as C

F = 'faithfulness'
R = 'answer_relevancy'
P = 'llm_context_precision_without_reference'
THIN = Side(style='thin', color='BFBFBF')
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def colour(v):
    if pd.isna(v):
        return 'F2F2F2'
    if v >= 0.8:
        return 'C6EFCE'
    if v >= 0.5:
        return 'FFEB9C'
    return 'FFC7CE'


def hdr(cell, text, fill='1F3864'):
    cell.value = text
    cell.font = Font(bold=True, color='FFFFFF')
    cell.fill = PatternFill('solid', fgColor=fill)
    cell.alignment = Alignment(horizontal='center', wrap_text=True, vertical='center')
    cell.border = BORDER


def main():
    res = pd.read_csv(C.RESULTS_CSV)
    meta = {r['tc_no']: r for r in csv.DictReader(open(C.WITH_CTX_CSV, encoding='utf-8'))}
    res['mode'] = res['tc_no'].map(lambda t: meta.get(t, {}).get('context_mode', ''))
    res['question'] = res['tc_no'].map(lambda t: meta.get(t, {}).get('question', ''))

    cited = res[res['mode'] == 'cited']
    fallb = res[res['mode'] != 'cited']

    wb = openpyxl.Workbook()

    # ---- Scores sheet -------------------------------------------------------
    ws = wb.active
    ws.title = 'RAGAS Scores'
    cols = [('TC', 8), ('Query', 50), ('Context mode', 16),
            ('Faithfulness', 13), ('Answer Relevancy', 14), ('Context Precision', 14), ('Note', 26)]
    for c, (name, w) in enumerate(cols, 1):
        hdr(ws.cell(1, c), name)
        ws.column_dimensions[get_column_letter(c)].width = w
    ws.row_dimensions[1].height = 30
    for i, (_, row) in enumerate(res.iterrows(), start=2):
        is_ref = row['mode'] != 'cited'
        note = 'Refusal / not-applicable\n(score not a defect)' if is_ref else (
            'LOW grounding - review citation' if row[F] < 0.5 else '')
        vals = [row['tc_no'], str(row['question'])[:160], row['mode'],
                round(row[F], 3), round(row[R], 3), round(row[P], 3), note]
        for c, v in enumerate(vals, 1):
            cell = ws.cell(i, c)
            cell.value = v
            cell.border = BORDER
            cell.alignment = Alignment(wrap_text=True, vertical='top',
                                       horizontal='center' if c in (1, 3, 4, 5, 6) else 'left')
        ws.cell(i, 4).fill = PatternFill('solid', fgColor=colour(row[F]))
        ws.cell(i, 5).fill = PatternFill('solid', fgColor=colour(row[R]))
        ws.cell(i, 6).fill = PatternFill('solid', fgColor=colour(row[P]))
        if is_ref:
            for c in (1, 2, 3, 7):
                ws.cell(i, c).fill = PatternFill('solid', fgColor='E7E6E6')
        elif row[F] < 0.5:
            ws.cell(i, 7).fill = PatternFill('solid', fgColor='FFC7CE')
        ws.row_dimensions[i].height = 34
    ws.freeze_panes = 'A2'

    # ---- Summary sheet ------------------------------------------------------
    sm = wb.create_sheet('Summary')
    for c, w in [(1, 30), (2, 14), (3, 14), (4, 16), (5, 10)]:
        sm.column_dimensions[get_column_letter(c)].width = w
    title = sm.cell(1, 1)
    title.value = 'NMC Chatbot V3.3 - RAGAS (reference-free, citation-grounded)'
    title.font = Font(bold=True, size=13, color='1F3864')
    sm.merge_cells('A1:E1')

    for c, h in enumerate(['Group', 'Faithfulness', 'Answer Relevancy', 'Context Precision', 'Rows'], 1):
        hdr(sm.cell(3, c), h)
    groups = [('ALL (32)', res), ('Citation-grounded (25)', cited), ('Refusal / fallback (7)', fallb)]
    for r, (label, sub) in enumerate(groups, start=4):
        sm.cell(r, 1, label).font = Font(bold=(r == 5))
        for c, m in enumerate([F, R, P], start=2):
            cell = sm.cell(r, c)
            val = sub[m].mean()
            cell.value = round(val, 3)
            cell.fill = PatternFill('solid', fgColor=colour(val))
            cell.alignment = Alignment(horizontal='center')
        sm.cell(r, 5, len(sub)).alignment = Alignment(horizontal='center')

    notes = [
        '',
        'How to read this:',
        '• Faithfulness = are the answer\'s claims supported by the EXACT pages the bot cited (0-1, higher better).',
        '• Answer Relevancy = does the answer address the question (does not use contexts).',
        '• Context Precision = were the cited/retrieved pages actually useful (reference-free variant).',
        '',
        '• "Citation-grounded" rows are scored against the bot\'s own cited source pages -> the trustworthy headline.',
        '• "Refusal / fallback" rows are correct "not-relevant / superseded" answers with no citation; RAGAS scores',
        '  these near 0 by design, so they are EXCLUDED from the quality read (see the Citation-grounded row).',
        '',
        'ACTION: rows flagged "LOW grounding - review citation" on the Scores sheet are candidate citation defects',
        '(the bot stated claims its own cited pages do not support).',
    ]
    r = 8
    for line in notes:
        sm.cell(r, 1, line).alignment = Alignment(wrap_text=False)
        sm.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
        if line.endswith(':'):
            sm.cell(r, 1).font = Font(bold=True)
        r += 1

    wb.save(C.RESULTS_XLSX)
    print(f'Wrote final report -> {C.RESULTS_XLSX}')
    print(f'  citation-grounded faithfulness: {cited[F].mean():.3f}  (n={len(cited)})')
    print(f'  low-grounding rows to review  : {list(cited[cited[F] < 0.5]["tc_no"])}')


if __name__ == '__main__':
    main()
