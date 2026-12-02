# -*- coding: utf-8 -*-
"""
Create the multi-session input template requested by the developer:
each approved NMC query repeated across several (session, time-slot, user) slots,
with blank columns for the chatbot's brief + detailed responses.

Fill in the blank response columns (one row per session) and run run_sessions.py.

Columns
-------
tc_no, question         : the approved query (pre-filled, do not change)
session_id, time_slot,
user                    : who/when this response was collected (pre-filled examples)
brief_response          : the chatbot's INITIAL concise answer
detailed_response       : the answer after "Get Detailed Answer" (optional)

Session slots = every (date x user) combination. Override with env, e.g.
  RAGAS_DATES="17-Jun-2026,18-Jun-2026" RAGAS_USERS="User-1,User-2,User-3" python make_sessions_template.py
"""
import os
import csv
import openpyxl
import config as C

OUT = C.WORK_DIR / 'sessions_input.csv'

# Data collected on 17 & 18 June by 3 users  ->  2 dates x 3 users = 6 sessions/query.
DATES = [d.strip() for d in os.getenv('RAGAS_DATES', '17-Jun-2026,18-Jun-2026').split(',') if d.strip()]
USERS = [u.strip() for u in os.getenv('RAGAS_USERS', 'User-1,User-2,User-3').split(',') if u.strip()]

# (session_id, time_slot/date, user) for each date x user pair
SLOTS = [(f'{u.split("-")[-1]}-{d.split("-")[0]}{d.split("-")[1]}', d, u)
         for d in DATES for u in USERS]


def approved_queries():
    wb = openpyxl.load_workbook(C.SOURCE_XLSX, data_only=True)
    ws = None
    for name in wb.sheetnames:
        if 'test case' in name.lower() or 're-test' in name.lower():
            ws = wb[name]
            break
    ws = ws or wb[wb.sheetnames[0]]
    out = []
    for r in range(3, ws.max_row + 1):
        q = ws.cell(r, C.COL_QUERY).value
        if q and str(q).strip():
            out.append((str(ws.cell(r, C.COL_TC).value).strip(), str(q).strip()))
    return out


def main():
    if OUT.exists():
        print(f'Refusing to overwrite existing {OUT}\n(remove it first if you want a fresh blank template).')
        return
    queries = approved_queries()
    slots = SLOTS
    rows = []
    for tc, q in queries:
        for sid, slot, user in slots:
            rows.append({'tc_no': tc, 'question': q, 'session_id': sid,
                         'time_slot': slot, 'user': user,
                         'brief_response': '', 'detailed_response': ''})
    with open(OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['tc_no', 'question', 'session_id', 'time_slot',
                                          'user', 'brief_response', 'detailed_response'])
        w.writeheader()
        w.writerows(rows)
    print(f'Wrote template: {OUT}')
    print(f'  {len(queries)} queries x {len(slots)} sessions = {len(rows)} rows to fill.')
    print('  Paste the brief (and optional detailed) responses, then run: python run_sessions.py')


if __name__ == '__main__':
    main()
