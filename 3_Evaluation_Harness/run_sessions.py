# -*- coding: utf-8 -*-
"""
Multi-session validation (developer-requested methodology).

Reads artifacts/sessions_input.csv  — each approved query answered across several
sessions / time-slots / users — scores every response, and aggregates per query to
show how CONSISTENT and ACCURATE the chatbot is across sessions.

Per-response measures
  correctness        : RAGAS faithfulness (grounded vs the bot's own cited pages)
  answers_question   : RAGAS answer_relevancy
  citation_relevance : RAGAS reference-free context precision
  source_accuracy    : share of the answer's citations whose doc+page exist locally
  format_ok          : brief answer is concise AND cites at least one source
The per-query consistency report (similarity-driven CONSISTENT / MINOR VARIATION /
VARIES verdict, plus by-date and by-user breakdowns) is built by sessions_report.py,
which this script calls after scoring.

Outputs:
  artifacts/sessions_results.csv  (per-response scores)
  ../2_Reports/NMC Chatbot V3.3 - Multi-Session Consistency Report.xlsx
"""
import os
import csv
import json
import numpy as np
import pandas as pd

from ragas import evaluate, EvaluationDataset
from ragas.llms import LangchainLLMWrapper
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.run_config import RunConfig
from ragas.metrics import faithfulness, answer_relevancy, LLMContextPrecisionWithoutReference

import config as C
import cited_contexts as CC

SESS_CSV = C.WORK_DIR / 'sessions_input.csv'
RES_CSV = C.WORK_DIR / 'sessions_results.csv'
OUT_XLSX = C.REPORTS_DIR / 'NMC Chatbot V3.3 - Multi-Session Consistency Report.xlsx'

CONCISE_MAX_WORDS = int(os.getenv('RAGAS_CONCISE_MAX_WORDS', '160'))
SIM_OK = 0.85          # response-similarity threshold for "consistent"
SPREAD_OK = 0.15       # faithfulness spread threshold for "consistent"
RUN_CONFIG = RunConfig(max_workers=4, timeout=300, max_retries=8)
METRICS = [faithfulness, answer_relevancy, LLMContextPrecisionWithoutReference()]


def load_rows():
    if not SESS_CSV.exists():
        raise SystemExit(f'Missing {SESS_CSV}\nRun: python make_sessions_template.py  (then fill it in)')
    with open(SESS_CSV, newline='', encoding='utf-8') as f:
        rows = [r for r in csv.DictReader(f)]
    ready = []
    for r in rows:
        ans = (r.get('detailed_response') or '').strip() or (r.get('brief_response') or '').strip()
        if ans:
            r['_answer'] = ans
            ready.append(r)
    if not ready:
        raise SystemExit('No responses filled in yet. Paste chatbot answers into sessions_input.csv first.')
    print(f'{len(ready)} responses across {len({r["tc_no"] for r in ready})} queries to evaluate.')
    return ready


def format_checks(row, maps, page_cache):
    brief = (row.get('brief_response') or '').strip()
    words = len(brief.split())
    has_cite = bool(CC.URL_RE.search(row['_answer']))
    concise = (words <= CONCISE_MAX_WORDS) if brief else None
    # source accuracy: citations whose doc+page resolve locally
    _ctx, resolved, missed = CC.cited_contexts_for(row['_answer'], maps, page_cache)
    total = resolved + missed
    src_acc = (resolved / total) if total else None
    return concise, has_cite, src_acc, total


def main():
    rows = load_rows()
    maps = CC.corpus_stem_map()
    page_cache = {}

    # contexts (citation-grounded) + format/source checks per response
    samples, extra = [], []
    for r in rows:
        ctxs, _res, _mis = CC.cited_contexts_for(r['_answer'], maps, page_cache)
        if not ctxs:
            ctxs = ['(no resolvable citation in this response)']
        samples.append({'user_input': r['question'], 'response': r['_answer'],
                        'retrieved_contexts': ctxs})
        concise, has_cite, src_acc, ncite = format_checks(r, maps, page_cache)
        extra.append({'concise': concise, 'has_cite': has_cite,
                      'source_accuracy': src_acc, 'n_citations': ncite})

    # RAGAS metrics
    llm = LangchainLLMWrapper(C.get_bedrock_chat())
    emb_lc = C.get_bedrock_embeddings()
    emb = LangchainEmbeddingsWrapper(emb_lc)
    print(f'Scoring {len(samples)} responses with RAGAS (judge={C.JUDGE_MODEL_ID})...')
    ds = EvaluationDataset.from_list(samples)
    rag = evaluate(dataset=ds, metrics=METRICS, llm=llm, embeddings=emb, run_config=RUN_CONFIG).to_pandas()

    # assemble per-response dataframe
    df = pd.DataFrame(rows)
    df['correctness'] = rag['faithfulness'].values
    df['answers_question'] = rag['answer_relevancy'].values
    df['citation_relevance'] = rag['llm_context_precision_without_reference'].values
    df['source_accuracy'] = [e['source_accuracy'] for e in extra]
    df['format_ok'] = [bool(e['concise']) and e['has_cite'] if e['concise'] is not None else None
                       for e in extra]
    keep = ['tc_no', 'question', 'session_id', 'time_slot', 'user', 'correctness',
            'answers_question', 'citation_relevance', 'source_accuracy', 'format_ok']
    df[keep].to_csv(RES_CSV, index=False)
    print(f'Wrote per-response scores -> {RES_CSV}')

    # Build the consistency workbook (corrected, similarity-driven verdict +
    # by-date / by-user breakdowns) from the per-response scores just written.
    import sessions_report
    sessions_report.main()


if __name__ == '__main__':
    main()
