# -*- coding: utf-8 -*-
"""
Step 1 - Build the RAGAS input CSV from the V3.3 workbook.

Reads the V3.3 'Test Cases' sheet and emits one CSV with:
    version, tc_no, question, ground_truth, answer

Queries (`question`) and Expected Responses (`ground_truth`) are taken VERBATIM
from the NMC officials' sheet. The `answer` is the chatbot's re-test response -
the Detailed column by default (set RAGAS_RESPONSE_KIND=brief for the brief one).
"""
import csv
import openpyxl
import config as C


def pick_sheet(wb):
    for name in wb.sheetnames:
        low = name.lower()
        if 'test case' in low or 're-test' in low:
            return wb[name]
    return wb[wb.sheetnames[0]]


def main():
    if not C.SOURCE_XLSX.exists():
        raise SystemExit(f'Source workbook not found:\n  {C.SOURCE_XLSX}')
    wb = openpyxl.load_workbook(C.SOURCE_XLSX, data_only=True)
    ws = pick_sheet(wb)
    print(f'Reading sheet: "{ws.title}"  |  answer column = {C.RESPONSE_KIND} (col {C.RESPONSE_COL})')

    rows, n_ans, n_ref = [], 0, 0
    for r in range(3, ws.max_row + 1):
        q = ws.cell(r, C.COL_QUERY).value
        if not q or not str(q).strip():
            continue
        tc = ws.cell(r, C.COL_TC).value
        expected = ws.cell(r, C.COL_EXPECTED).value or ''
        answer = ws.cell(r, C.RESPONSE_COL).value or ''
        if str(answer).strip():
            n_ans += 1
        if str(expected).strip():
            n_ref += 1
        rows.append({
            'version': '3.3',
            'tc_no': str(tc).strip() if tc else f'row{r}',
            'question': str(q).strip(),
            'ground_truth': str(expected).strip(),
            'answer': str(answer).strip(),
        })

    with open(C.INPUT_CSV, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['version', 'tc_no', 'question', 'ground_truth', 'answer'])
        w.writeheader()
        w.writerows(rows)

    print(f'Wrote {len(rows)} rows -> {C.INPUT_CSV}')
    print(f'  with chatbot answer   : {n_ans}')
    print(f'  with reference answer : {n_ref}')
    print('\nNext:  python build_index.py   (once)  ->  python retrieve.py  ->  python run_ragas.py')


if __name__ == '__main__':
    main()
