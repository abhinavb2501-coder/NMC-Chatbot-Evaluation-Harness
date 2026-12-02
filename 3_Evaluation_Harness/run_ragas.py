# -*- coding: utf-8 -*-
"""
Step 3 - Run RAGAS and write scores.

Judge LLM + embeddings run on AWS Bedrock. Rows are split by whether they have a
reference (Expected Response):

  * with reference    -> faithfulness, answer_relevancy, context_precision,
                         context_recall, answer_correctness
  * without reference -> faithfulness, answer_relevancy,
                         context_precision (reference-free variant)

(The V3.2 cases mostly have no content reference - they were about response
*style/length* - so only the reference-free metrics are meaningful there.)

Outputs:
  artifacts/ragas_results.csv
  ../National Medical Commission (NMC) – AI Chatbot Testing V 3.3 (RAGAS Scores).xlsx
"""
import os
import csv
import json
import pandas as pd

from ragas import evaluate, EvaluationDataset
from ragas.llms import LangchainLLMWrapper
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.run_config import RunConfig
from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_precision,            # LLM context precision WITH reference
    context_recall,
    answer_correctness,
)
from ragas.metrics import LLMContextPrecisionWithoutReference

import config as C

REF_METRICS = [faithfulness, answer_relevancy, context_precision, context_recall, answer_correctness]
NOREF_METRICS = [faithfulness, answer_relevancy, LLMContextPrecisionWithoutReference()]

# Evaluation mode:
#   reference_free (DEFAULT) - the NMC "Expected Response" cells are terse citation
#       pointers ("As per MSMER-2023..."), NOT full reference answers, so the
#       reference-based metrics (context_recall, answer_correctness, with-reference
#       context_precision) are invalid and collapse to ~0. We therefore score every
#       row with faithfulness + answer_relevancy + reference-free context_precision.
#   full - use only when ground_truth holds genuine, complete reference answers.
MODE = os.getenv('RAGAS_MODE', 'reference_free')

RUN_CONFIG = RunConfig(max_workers=4, timeout=300, max_retries=8)


def load_rows():
    if not C.WITH_CTX_CSV.exists():
        raise SystemExit('Missing contexts file - run:  python retrieve.py')
    with open(C.WITH_CTX_CSV, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    ready, skipped = [], []
    for r in rows:
        if r.get('answer', '').strip():
            ready.append(r)
        else:
            skipped.append(r['version'] + '/' + r['tc_no'])
    if skipped:
        print(f'WARNING: {len(skipped)} rows have no chatbot answer and will be skipped:')
        print('   ', ', '.join(skipped))
    if not ready:
        raise SystemExit('No rows have a chatbot answer yet. Fill the "answer" column first.')
    return ready


def to_sample(r, with_reference):
    s = {
        'user_input': r['question'],
        'response': r['answer'],
        'retrieved_contexts': json.loads(r['contexts']) if r.get('contexts') else [],
    }
    if with_reference:
        s['reference'] = r['ground_truth']
    return s


def run_group(rows, metrics, with_reference, llm, emb):
    if not rows:
        return pd.DataFrame()
    ds = EvaluationDataset.from_list([to_sample(r, with_reference) for r in rows])
    result = evaluate(
        dataset=ds, metrics=metrics, llm=llm, embeddings=emb, run_config=RUN_CONFIG,
    )
    df = result.to_pandas()
    df.insert(0, 'tc_no', [r['tc_no'] for r in rows])
    df.insert(0, 'version', [r['version'] for r in rows])
    return df


def write_xlsx(df):
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter

    metric_cols = [c for c in df.columns if c not in
                   ('version', 'tc_no', 'user_input', 'response', 'reference', 'retrieved_contexts')]

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = 'RAGAS Scores'
    thin = Side(style='thin', color='BFBFBF')
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    cols = ['version', 'tc_no'] + metric_cols
    for c, name in enumerate(cols, 1):
        cell = ws.cell(1, c, name)
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = PatternFill('solid', fgColor='1F3864')
        cell.alignment = Alignment(horizontal='center', wrap_text=True)
        cell.border = border
    ws.column_dimensions['A'].width = 9
    ws.column_dimensions['B'].width = 10

    def colour(v):
        if v is None or (isinstance(v, float) and pd.isna(v)):
            return 'F2F2F2'
        if v >= 0.8:
            return 'C6EFCE'
        if v >= 0.6:
            return 'FFEB9C'
        return 'FFC7CE'

    for i, (_, row) in enumerate(df.iterrows(), start=2):
        ws.cell(i, 1, row['version']).border = border
        ws.cell(i, 2, row['tc_no']).border = border
        for c, m in enumerate(metric_cols, start=3):
            v = row.get(m)
            cell = ws.cell(i, c)
            cell.value = round(float(v), 3) if pd.notna(v) else None
            cell.fill = PatternFill('solid', fgColor=colour(v if pd.notna(v) else None))
            cell.alignment = Alignment(horizontal='center')
            cell.border = border
            ws.column_dimensions[get_column_letter(c)].width = max(16, len(m) + 2)

    # summary sheet -----------------------------------------------------------
    sm = wb.create_sheet('Summary')
    sm.column_dimensions['A'].width = 16
    for c, m in enumerate(metric_cols, start=2):
        sm.column_dimensions[get_column_letter(c)].width = max(16, len(m) + 2)
    sm.cell(1, 1, 'Mean score').font = Font(bold=True)
    headers = ['Group'] + metric_cols
    for c, h in enumerate(headers, 1):
        cell = sm.cell(2, c, h)
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = PatternFill('solid', fgColor='1F3864')
    groups = [('ALL', df)] + [(f'V{v}', df[df.version == v]) for v in sorted(df.version.unique())]
    r = 3
    for label, sub in groups:
        if sub.empty:
            continue
        sm.cell(r, 1, label).font = Font(bold=True)
        for c, m in enumerate(metric_cols, start=2):
            val = sub[m].dropna().mean() if m in sub else float('nan')
            cell = sm.cell(r, c)
            cell.value = round(float(val), 3) if pd.notna(val) else None
            cell.fill = PatternFill('solid', fgColor=colour(val if pd.notna(val) else None))
            cell.alignment = Alignment(horizontal='center')
        r += 1

    wb.save(C.RESULTS_XLSX)
    print(f'Wrote scores workbook -> {C.RESULTS_XLSX}')


def main():
    rows = load_rows()
    llm = LangchainLLMWrapper(C.get_bedrock_chat())
    emb = LangchainEmbeddingsWrapper(C.get_bedrock_embeddings())

    parts = []
    if MODE == 'full':
        with_ref = [r for r in rows if r['ground_truth'].strip()]
        no_ref = [r for r in rows if not r['ground_truth'].strip()]
        print(f'MODE=full | {len(with_ref)} rows WITH reference, {len(no_ref)} WITHOUT '
              f'(judge={C.JUDGE_MODEL_ID})')
        if with_ref:
            parts.append(run_group(with_ref, REF_METRICS, True, llm, emb))
        if no_ref:
            parts.append(run_group(no_ref, NOREF_METRICS, False, llm, emb))
    else:
        print(f'MODE=reference_free | {len(rows)} rows, metrics: faithfulness, '
              f'answer_relevancy, context_precision(no-ref) (judge={C.JUDGE_MODEL_ID})')
        parts.append(run_group(rows, NOREF_METRICS, False, llm, emb))

    df = pd.concat(parts, ignore_index=True, sort=False)
    df.to_csv(C.RESULTS_CSV, index=False)
    print(f'Wrote per-row results -> {C.RESULTS_CSV}')
    write_xlsx(df)

    metric_cols = [c for c in df.columns if c not in
                   ('version', 'tc_no', 'user_input', 'response', 'reference', 'retrieved_contexts')]
    print('\n=== Mean scores (all rows) ===')
    for m in metric_cols:
        print(f'  {m:<28} {df[m].dropna().mean():.3f}')


if __name__ == '__main__':
    main()
