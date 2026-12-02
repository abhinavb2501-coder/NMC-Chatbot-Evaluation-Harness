# -*- coding: utf-8 -*-
"""
Adapter: build artifacts/sessions_input.csv from the V3.3 source workbook, which
holds one sheet per (user x date), e.g. "TC Akhilesh(Re-test 17-06)".

Each sheet uses the standard V3.3 column layout (row 2 header, data from row 3):
  1 TC | 2 Query | 3 Expected | ... | 7 Brief | 8 Detailed | ...
"""
import re
import csv
import openpyxl
import config as C

OUT = C.WORK_DIR / 'sessions_input.csv'
DATE_MAP = {'17-06': '17-Jun-2026', '18-06': '18-Jun-2026'}


def parse_sheet(name):
    """'TC Abhinav (Re-test 17-06)' -> ('Abhinav', '17-Jun-2026')."""
    user = re.sub(r'\(.*$', '', name).replace('TC', '', 1).strip()
    date = next((v for k, v in DATE_MAP.items() if k in name), None)
    if not date:
        m = re.search(r'(\d{2}-\d{2})', name)
        date = m.group(1) if m else name
    return user, date


def main():
    wb = openpyxl.load_workbook(C.SOURCE_XLSX, data_only=True)
    rows = []
    for sh in wb.sheetnames:
        user, date = parse_sheet(sh)
        ws = wb[sh]
        n = 0
        for r in range(3, ws.max_row + 1):
            q = ws.cell(r, C.COL_QUERY).value
            if not q or not str(q).strip():
                continue
            tc = str(ws.cell(r, C.COL_TC).value).strip()
            brief = ws.cell(r, C.COL_BRIEF).value or ''
            detailed = ws.cell(r, C.COL_DETAILED).value or ''
            short = ''.join(date.split('-')[:2])              # 17Jun
            rows.append({
                'tc_no': tc, 'question': str(q).strip(),
                'session_id': f'{user}-{short}', 'time_slot': date, 'user': user,
                'brief_response': str(brief).strip(),
                'detailed_response': str(detailed).strip(),
            })
            n += 1
        print(f'  {sh:34} -> user={user:9} date={date}  ({n} rows)')

    with open(OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['tc_no', 'question', 'session_id', 'time_slot',
                                          'user', 'brief_response', 'detailed_response'])
        w.writeheader()
        w.writerows(rows)
    users = sorted({r['user'] for r in rows})
    dates = sorted({r['time_slot'] for r in rows})
    queries = sorted({r['tc_no'] for r in rows}, key=lambda x: int(re.sub(r'\D', '', x) or 0))
    print(f'\nWrote {len(rows)} responses -> {OUT}')
    print(f'  users: {users}')
    print(f'  dates: {dates}')
    print(f'  queries: {len(queries)} ({queries[0]}..{queries[-1]})')


if __name__ == '__main__':
    main()
