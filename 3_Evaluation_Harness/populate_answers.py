# -*- coding: utf-8 -*-
"""
Helper - fill the `answer` column of ragas_input.csv from a source workbook's
"Bot's Responce" column.

Default source = the ORIGINAL V3.1 / V3.2 sheets (PRE-FIX responses) so the
pipeline can produce a baseline before the post-fix re-test answers exist.

To score the POST-FIX bot instead, paste the re-test replies into the V3.3
workbook's "Bot's Response (Re-test)" column and run with --source v33.
"""
import sys
import csv
import openpyxl
import config as C

# (version, source_xlsx, sheet, tc_col, botresponse_col)
PREFIX_SOURCES = [
    ('3.1', C.ROOT / 'National Medical Commission (NMC) – AI Chatbot Testing V 3.1.xlsx', 'Test Cases', 1, 4),
    ('3.2', C.ROOT / 'National Medical Commission (NMC) – AI Chatbot Testing V 3.2.xlsx', 'Test Cases', 1, 5),
]
# V3.3 re-test: Bot's Response (Re-test) is column 8 in both Test Cases sheets
V33_SOURCES = [
    ('3.1', C.SOURCE_XLSX, 'Test Cases V3.1 (Re-test)', 1, 8),
    ('3.2', C.SOURCE_XLSX, 'Test Cases V3.2 (Re-test)', 1, 8),
]


def collect(sources):
    answers = {}
    for version, path, sheet, tc_col, ans_col in sources:
        wb = openpyxl.load_workbook(path, data_only=True)
        ws = wb[sheet]
        for r in range(2, ws.max_row + 1):
            tc = ws.cell(r, tc_col).value
            ans = ws.cell(r, ans_col).value
            if tc and ans and str(ans).strip():
                answers[(version, str(tc).strip())] = str(ans).strip()
    return answers


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'prefix'
    sources = V33_SOURCES if which in ('v33', 'post', 'postfix') else PREFIX_SOURCES
    answers = collect(sources)

    with open(C.INPUT_CSV, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    filled = 0
    for row in rows:
        a = answers.get((row['version'], row['tc_no']))
        if a:
            row['answer'] = a
            filled += 1
    with open(C.INPUT_CSV, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['version', 'tc_no', 'question', 'ground_truth', 'answer'])
        w.writeheader()
        w.writerows(rows)
    print(f"source = {which.upper()}  ->  filled {filled}/{len(rows)} answers in {C.INPUT_CSV}")


if __name__ == '__main__':
    main()
