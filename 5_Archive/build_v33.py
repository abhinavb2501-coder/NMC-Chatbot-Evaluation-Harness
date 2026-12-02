# -*- coding: utf-8 -*-
"""
Build the V3.3 re-validation workbook for the NMC AI Chatbot.

Source of truth for QUERIES and EXPECTED RESPONSES is the two sheets supplied by
NMC officials (V3.1 and V3.2). Those two columns are copied VERBATIM - nothing is
re-worded. Everything else (previous status, previous QA remark, related defect,
fresh re-test columns) is reference / blank-for-tester scaffolding.
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

SRC_31 = 'National Medical Commission (NMC) – AI Chatbot Testing V 3.1.xlsx'
SRC_32 = 'National Medical Commission (NMC) – AI Chatbot Testing V 3.2.xlsx'
OUT = 'National Medical Commission (NMC) – AI Chatbot Testing V 3.3 (Re-Validation).xlsx'

DEV_CLAIM = "Reported fixed by developer (email dated 17-Jun-2026)"

# ---- styles -----------------------------------------------------------------
NAVY = '1F3864'
BLUE = '2E5496'
LIGHT = 'D9E1F2'
YELLOW = 'FFF2CC'
GREEN = 'E2EFDA'
GREY = 'F2F2F2'
ORANGE = 'FCE4D6'

THIN = Side(style='thin', color='BFBFBF')
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
HFONT = Font(name='Calibri', size=11, bold=True, color='FFFFFF')
CFONT = Font(name='Calibri', size=10, color='000000')
WRAP_TOP = Alignment(wrap_text=True, vertical='top', horizontal='left')
CENTER = Alignment(wrap_text=True, vertical='center', horizontal='center')


def style_header(ws, row, ncols, fill=NAVY):
    for c in range(1, ncols + 1):
        cell = ws.cell(row, c)
        cell.font = HFONT
        cell.fill = PatternFill('solid', fgColor=fill)
        cell.alignment = CENTER
        cell.border = BORDER


def map_defects(remark, status, version):
    """Best-effort, conservative mapping of a test case to the cross-cutting
    defect IDs based on keywords in the previous QA remark / status. Only applied
    to cases that were NOT a clean PASS, so clean passes stay blank. The tester
    can refine."""
    sval = (status or '').strip().upper()
    # Clean pass with no flagged issue -> no defect link.
    if sval == 'PASS' or not sval:
        return ''
    t = ((remark or '') + ' ' + (status or '')).lower()
    ids = []
    if any(k in t for k in ['date', 'meeting dated', '16.12', '28-01', 'deadline']):
        ids.append('DT_06')
    if any(k in t for k in ['source', 'url', 'pdf', 'cite', 'citation', 'document', 'suspended clause', 'wrong']):
        ids.append('DT_03' if version == '3.1' else 'DT_03/DT_08')
    if any(k in t for k in ['fallback', 'unable', 'not relevant', 'incomplete', 'reframe', 'should be']):
        ids.append('DT_05')
    if version == '3.2':
        if 'too long' in t or 'detailed' in t or 'length' in t:
            ids.append('DT_09')
        if 'repetitive' in t:
            ids.append('DT_09')
        if 'originally issued by mci' in t or 'administration' in t:
            ids.append('DT_11')
    # de-dup, keep order
    seen, out = set(), []
    for i in ids:
        if i not in seen:
            seen.add(i)
            out.append(i)
    return ', '.join(out)


# ---- column plans -----------------------------------------------------------
# (header, width)  -- re-test columns are appended blank
TC_COLS = [
    ('TC No.', 9),
    ('Query / User Input\n(as given by NMC officials)', 34),
    ('Expected Response (Reference Answer)\n(as given by NMC officials)', 40),
    ("NMC Officials' Previous Remarks", 26),          # only meaningful for V3.2
    ('Previous Status', 14),
    ('Previous QA Remarks', 38),
    ('Related Defect ID(s)', 16),
    ("Bot's Response (Re-test)", 40),
    ('Re-test Status\n(Pass / Partial / Fail)', 16),
    ('QA Remarks (Re-test)', 30),
    ('Re-test Date', 13),
]

DEF_COLS = [
    ('Defect ID', 11),
    ('Defect Name', 30),
    ('Defect Description', 42),
    ('Steps to Reproduce', 30),
    ('Actual Result', 26),
    ('Expected Result', 26),
    ('Priority', 11),
    ('Module', 18),
    ("Developer's Claim", 24),
    ('Re-test Status\n(Pass / Fail)', 15),
    ('Re-test Remarks', 30),
    ('Re-test Date', 13),
]

STATUS_TC = '"Pass,Partial Pass,Partial Fail,Fail,Not Tested"'
STATUS_DEF = '"Pass (Fixed),Fail (Not Fixed),Partially Fixed,Not Tested"'


def add_dropdown(ws, formula, col_letter, first_row, last_row):
    dv = DataValidation(type='list', formula1=formula, allow_blank=True)
    dv.error = 'Pick a value from the list'
    dv.prompt = 'Select re-test result'
    ws.add_data_validation(dv)
    dv.add(f'{col_letter}{first_row}:{col_letter}{last_row}')


def build_testcases(out_wb, src_path, sheet_title, version):
    swb = openpyxl.load_workbook(src_path, data_only=True)
    sws = swb['Test Cases']

    # column indices in source differ between versions
    if version == '3.1':
        idx = dict(tc=1, query=2, expected=3, nmc_prev=None, status=5, qa=6)
    else:  # 3.2
        idx = dict(tc=1, query=2, expected=3, nmc_prev=4, status=6, qa=7)

    # last populated query row
    last = 0
    for r in range(2, sws.max_row + 1):
        if sws.cell(r, idx['query']).value not in (None, ''):
            last = r

    ws = out_wb.create_sheet(sheet_title)
    # title banner
    ncols = len(TC_COLS)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncols)
    t = ws.cell(1, 1)
    t.value = f"NMC AI Chatbot - Test Cases (Version {version}) - RE-VALIDATION  |  Queries & Expected Responses are verbatim from NMC officials' sheet  |  {DEV_CLAIM}"
    t.font = Font(name='Calibri', size=11, bold=True, color='FFFFFF')
    t.fill = PatternFill('solid', fgColor=BLUE)
    t.alignment = Alignment(wrap_text=True, vertical='center', horizontal='left')
    ws.row_dimensions[1].height = 30

    # header row (row 2)
    for c, (h, w) in enumerate(TC_COLS, start=1):
        ws.cell(2, c).value = h
        ws.column_dimensions[ws.cell(2, c).column_letter].width = w
    style_header(ws, 2, ncols)
    ws.row_dimensions[2].height = 46

    # data rows
    out_r = 3
    for r in range(2, last + 1):
        tc = sws.cell(r, idx['tc']).value
        query = sws.cell(r, idx['query']).value
        expected = sws.cell(r, idx['expected']).value
        nmc_prev = sws.cell(r, idx['nmc_prev']).value if idx['nmc_prev'] else None
        status = sws.cell(r, idx['status']).value
        qa = sws.cell(r, idx['qa']).value
        related = map_defects(qa if qa else '', str(status) if status else '', version)

        vals = [tc, query, expected, nmc_prev, status, qa, related, None, None, None, None]
        for c, v in enumerate(vals, start=1):
            cell = ws.cell(out_r, c)
            cell.value = v
            cell.font = CFONT
            cell.alignment = WRAP_TOP
            cell.border = BORDER
        # zebra + highlight blank re-test block
        base = GREY if out_r % 2 else 'FFFFFF'
        for c in range(1, 8):
            ws.cell(out_r, c).fill = PatternFill('solid', fgColor=base)
        for c in range(8, ncols + 1):       # re-test block highlighted yellow
            ws.cell(out_r, c).fill = PatternFill('solid', fgColor=YELLOW)
        # color the previous-status cell
        sval = (str(status).strip().upper() if status else '')
        if sval.startswith('PASS'):
            ws.cell(out_r, 5).fill = PatternFill('solid', fgColor=GREEN)
        elif 'PARTIAL' in sval:
            ws.cell(out_r, 5).fill = PatternFill('solid', fgColor=ORANGE)
        elif sval.startswith('FAIL'):
            ws.cell(out_r, 5).fill = PatternFill('solid', fgColor='F8CBAD')
        ws.row_dimensions[out_r].height = 95
        out_r += 1

    add_dropdown(ws, STATUS_TC, 'I', 3, out_r - 1)
    ws.freeze_panes = 'A3'
    return last - 1  # count


def build_defects(out_wb, src_path, sheet_title, version):
    swb = openpyxl.load_workbook(src_path, data_only=True)
    sws = swb['Defects']
    # last real defect row (skip #N/A)
    last = 0
    for r in range(2, sws.max_row + 1):
        idv = sws.cell(r, 1).value
        if idv not in (None, '') and str(idv).strip() != '#N/A':
            last = r

    ws = out_wb.create_sheet(sheet_title)
    ncols = len(DEF_COLS)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncols)
    t = ws.cell(1, 1)
    t.value = f"NMC AI Chatbot - Defect Tracker (Version {version}) - RE-VALIDATION  |  {DEV_CLAIM} - update Re-test Status after verifying each fix"
    t.font = Font(name='Calibri', size=11, bold=True, color='FFFFFF')
    t.fill = PatternFill('solid', fgColor=BLUE)
    t.alignment = Alignment(wrap_text=True, vertical='center', horizontal='left')
    ws.row_dimensions[1].height = 30

    for c, (h, w) in enumerate(DEF_COLS, start=1):
        ws.cell(2, c).value = h
        ws.column_dimensions[ws.cell(2, c).column_letter].width = w
    style_header(ws, 2, ncols, fill=NAVY)
    ws.row_dimensions[2].height = 40

    out_r = 3
    for r in range(2, last + 1):
        # source defects: 1 ID,2 Name,3 Desc,4 Steps,5 Actual,6 Expected,7 Priority,8 Module
        vals = [sws.cell(r, c).value for c in range(1, 9)]
        vals += [DEV_CLAIM, None, None, None]
        for c, v in enumerate(vals, start=1):
            cell = ws.cell(out_r, c)
            cell.value = v
            cell.font = CFONT
            cell.alignment = WRAP_TOP
            cell.border = BORDER
        base = GREY if out_r % 2 else 'FFFFFF'
        for c in range(1, 9):
            ws.cell(out_r, c).fill = PatternFill('solid', fgColor=base)
        ws.cell(out_r, 9).fill = PatternFill('solid', fgColor=LIGHT)
        for c in range(10, ncols + 1):
            ws.cell(out_r, c).fill = PatternFill('solid', fgColor=YELLOW)
        # priority colour
        pr = (str(vals[6]).strip().lower() if vals[6] else '')
        if pr == 'critical':
            ws.cell(out_r, 7).fill = PatternFill('solid', fgColor='F8CBAD')
        elif pr == 'high':
            ws.cell(out_r, 7).fill = PatternFill('solid', fgColor=ORANGE)
        ws.row_dimensions[out_r].height = 70
        out_r += 1

    add_dropdown(ws, STATUS_DEF, 'J', 3, out_r - 1)
    ws.freeze_panes = 'A3'
    return last - 1


def build_summary(out_wb, counts):
    ws = out_wb.create_sheet('Re-Validation Summary', 0)
    ws.column_dimensions['A'].width = 3
    ws.column_dimensions['B'].width = 40
    ws.column_dimensions['C'].width = 62

    ws.merge_cells('B2:C2')
    h = ws['B2']
    h.value = 'National Medical Commission (NMC) – AI Chatbot\nTesting V3.3 — Re-Validation Sheet'
    h.font = Font(size=14, bold=True, color='FFFFFF')
    h.fill = PatternFill('solid', fgColor=NAVY)
    h.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center')
    ws.row_dimensions[2].height = 48
    ws['C2'].fill = PatternFill('solid', fgColor=NAVY)

    rows = [
        ('Purpose', "Re-validate the NMC AI Chatbot after the developer's fixes to the V3.1 and V3.2 defect lists."),
        ('Developer status', DEV_CLAIM),
        ('Prepared on', '17-Jun-2026'),
        ('', ''),
        ('IMPORTANT — Source of queries', "All 'Query / User Input' and 'Expected Response' values are copied VERBATIM from the V3.1 and V3.2 sheets authored by NMC officials. Do NOT edit these two columns."),
        ('Scope', 'Full regression — every test case from V3.1 (24) and V3.2 (10) is re-tested, not only the previously-failed ones.'),
        ('', ''),
        ('Sheets in this workbook', ''),
        ('   • Test Cases V3.1 (Re-test)', f"{counts['tc31']} content/accuracy queries (TC-Q1…TC-Q{counts['tc31']})"),
        ('   • Defects V3.1 (Re-test)', f"{counts['def31']} functional defects (DT_01…)"),
        ('   • Test Cases V3.2 (Re-test)', f"{counts['tc32']} response-style queries (TC-Q1…TC-Q{counts['tc32']})"),
        ('   • Defects V3.2 (Re-test)', f"{counts['def32']} functional defects (DT_01…)"),
        ('', ''),
        ('How to use', "1. Ask each query to the chatbot in a FRESH session.\n2. Paste the bot reply in \"Bot's Response (Re-test)\".\n3. Compare against Expected Response + the Previous QA Remark (what was wrong).\n4. Set \"Re-test Status\" from the dropdown and add remarks + date.\n5. In the Defect sheets, mark each DT_ item Pass (Fixed) / Fail (Not Fixed)."),
        ('Colour legend', "Yellow columns = blank, to be filled during re-test.  Green/Orange/Red = previous status (Pass / Partial / Fail).  'Related Defect ID(s)' is a best-effort link from the old QA remark — refine as needed."),
    ]
    r = 4
    for label, val in rows:
        a = ws.cell(r, 2)
        a.value = label
        a.font = Font(bold=True, size=10, color=NAVY) if label and not label.startswith('   ') else Font(size=10, color='000000')
        a.alignment = WRAP_TOP
        b = ws.cell(r, 3)
        b.value = val
        b.font = Font(size=10)
        b.alignment = WRAP_TOP
        if label in ('IMPORTANT — Source of queries',):
            a.fill = PatternFill('solid', fgColor=YELLOW)
            b.fill = PatternFill('solid', fgColor=YELLOW)
        ws.row_dimensions[r].height = 30 if len(str(val)) < 70 else 70
        r += 1


def main():
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    c = {}
    c['tc31'] = build_testcases(wb, SRC_31, 'Test Cases V3.1 (Re-test)', '3.1')
    c['def31'] = build_defects(wb, SRC_31, 'Defects V3.1 (Re-test)', '3.1')
    c['tc32'] = build_testcases(wb, SRC_32, 'Test Cases V3.2 (Re-test)', '3.2')
    c['def32'] = build_defects(wb, SRC_32, 'Defects V3.2 (Re-test)', '3.2')
    build_summary(wb, c)
    wb.save(OUT)
    print('Saved:', OUT)
    print('Counts:', c)


if __name__ == '__main__':
    main()
