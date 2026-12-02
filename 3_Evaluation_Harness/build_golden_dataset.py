# -*- coding: utf-8 -*-
"""
Build a GOLDEN DATASET (ground_truth reference answers) for the V3.3 test queries.

For each query we:
  1. Identify source documents from the NMC "Expected Response" pointer AND the
     bot's own citations (union of both).
  2. Pull the relevant pages from the local corpus.
  3. Use the Bedrock judge LLM to synthesize a complete, factual reference answer
     grounded ONLY in those pages.

This enables the full 5-metric RAGAS evaluation:
  faithfulness, answer_relevancy, context_precision, context_recall, answer_correctness

Output:
  artifacts/golden_dataset.csv   (tc_no, question, ground_truth, source_pages)
  artifacts/golden_dataset.json  (same, for inspection)
"""
import csv
import re
import json
import time
from pathlib import Path

import config as C
import cited_contexts as CC

OUT_CSV = C.WORK_DIR / 'golden_dataset.csv'
OUT_JSON = C.WORK_DIR / 'golden_dataset.json'

# Mapping from Expected-column document references to corpus file stems/keywords
# (manually curated from the NMC official's shorthand)
EXPECTED_DOC_HINTS = {
    'TC-Q1': ['246253', 'MARB Guidelines AY 2024-2025-1', '18-8-2023', 'PublicNotice_22-12-2025'],
    'TC-Q2': ['231281'],
    'TC-Q3': ['MARB Guidelines AY 2024-2025-1', '18-8-2023', 'PublicNotice_07-jan-2026'],
    'TC-Q4': ['231275', 'document-113_merged', '246253'],
    'TC-Q5': ['Pub Notice - AEBAS', 'Adivsory in connection to implementatin of AEBAS'],
    'TC-Q6': ['MARB_PublicNotice_OnlineApplications'],
    'TC-Q7': ['246253', '18-8-2023'],
    'TC-Q8': [],  # "question is incomplete"
    'TC-Q9': ['MCI_ethics_2002', 'Professional Conduct'],
    'TC-Q10': ['248297', 'NMC_RMP_Conduct_Regulations_2023'],
    'TC-Q11': ['MCI_ethics_2002', 'Professional Conduct'],
    'TC-Q12': ['NExT', '231283'],
    'TC-Q13': ['13-Jul-2023_origin', 'PublicNotice13-Jul-2023'],
    'TC-Q14': ['Election'],
    'TC-Q15': [],  # "not relevant" - MCI superseded
    'TC-Q16': [],  # "not relevant" - committee replaced
    'TC-Q17': ['246253', 'GMER'],
    'TC-Q18': ['246253', 'GMER'],
    'TC-Q19': [],  # "not relevant" - MCI superseded
    'TC-Q20': [],  # "not relevant" - Act repealed
    'TC-Q21': ['18-8-2023', 'Amendment Notification_02-07-2025'],
    'TC-Q22': ['18-8-2023', 'FAQ for MSR', 'MARB_PublicNotice_OnlineApplications'],
    'TC-Q23': ['nmc_members'],
    'TC-Q24': ['PublicNotice_inclusionofPGqualification_20-12-24', 'Regonition regulation'],
    'TC-Q25': ['246253', '18-8-2023', 'MARB Guidelines AY 2024-2025-1'],
    'TC-Q26': ['231275', 'Eligibility'],
    'TC-Q27': ['246253', '18-8-2023'],
    'TC-Q28': [],  # grievance portal
    'TC-Q29': ['NExT', '13-Jul-2023_origin'],
    'TC-Q30': ['231275', 'Stipend'],
    'TC-Q31': ['231275', 'clerkship'],
    'TC-Q32': ['nmc_members'],
}

NOT_RELEVANT_ANSWERS = {
    'TC-Q15': (
        "This question is not relevant to the current regulatory framework. "
        "The Medical Council of India (MCI) has been superseded by the National Medical Commission (NMC) "
        "under the NMC Act, 2019. Meetings of the Commission and the Medical Advisory Council are now "
        "conducted as per the provisions of the NMC Act, 2019, not the old MCI procedural rules."
    ),
    'TC-Q16': (
        "This question is not relevant to the current regulatory framework. "
        "The Postgraduate Medical Education Committee has been replaced by the Post Graduate Medical "
        "Education Board (PGMEB) under the NMC Act, 2019. The term of office and procedures are now "
        "governed by the NMC Act, 2019, not the old MCI committee structure."
    ),
    'TC-Q19': (
        "This question is not relevant. The Medical Council of India (MCI) has been superseded by the "
        "National Medical Commission (NMC) via the NMC Act, 2019. Elections to the MCI no longer occur; "
        "NMC members are appointed as per the provisions of the NMC Act, 2019."
    ),
    'TC-Q20': (
        "This question is not relevant. The Indian Medical Degrees Act, 1916 was repealed by the "
        "Repealing and Amending Act, 2016. The regulation of medical degrees and qualifications in India "
        "is now governed by the NMC Act, 2019 and its associated regulations."
    ),
}


def find_corpus_files(hints, maps):
    """Resolve hint strings to actual corpus file Paths."""
    found = []
    for hint in hints:
        fp = CC.resolve_file(hint, maps)
        if fp:
            found.append(fp)
        else:
            n = CC._norm(hint)
            cands = [fp for cn, fp in maps['normed'] if n in cn or cn in n]
            if cands:
                found.append(cands[0])
    return list(dict.fromkeys(found))


def gather_source_pages(tc, question, bot_answer, expected, maps, page_cache):
    """Gather relevant corpus pages from both Expected hints and bot citations."""
    pages_text = []
    sources_used = []

    # 1. From Expected-column document hints
    hints = EXPECTED_DOC_HINTS.get(tc, [])
    hint_files = find_corpus_files(hints, maps)
    for fp in hint_files:
        if fp not in page_cache:
            page_cache[fp] = CC.load_pages(fp)
        pages = page_cache[fp]
        # Pull first few pages (most relevant content usually at start)
        for pn in sorted(pages.keys())[:5]:
            txt = pages[pn].strip()
            if txt and len(txt) > 50:
                pages_text.append(f'[{fp.stem} p.{pn}]\n{txt}')
                sources_used.append(f'{fp.stem} p.{pn}')

    # 2. From bot's own citations (adds pages the bot specifically referenced)
    if bot_answer:
        ctxs, _, _ = CC.cited_contexts_for(bot_answer, maps, page_cache)
        for ctx in ctxs:
            if ctx not in pages_text:
                pages_text.append(ctx)
                m = re.match(r'\[(.+?)\]', ctx)
                if m:
                    sources_used.append(m.group(1))

    # Deduplicate and cap total context to ~30k chars
    seen = set()
    unique = []
    for p in pages_text:
        key = p[:200]
        if key not in seen:
            seen.add(key)
            unique.append(p)
    total = 0
    capped = []
    for p in unique:
        if total + len(p) > 30000:
            break
        capped.append(p)
        total += len(p)

    return capped, sources_used


def synthesize_gold_answer(question, expected, source_pages, llm):
    """Use the judge LLM to synthesize a gold reference answer from source pages."""
    context_block = '\n\n---\n\n'.join(source_pages)

    prompt = f"""You are creating a GOLD STANDARD reference answer for evaluating an AI chatbot about India's National Medical Commission (NMC) regulations.

QUESTION: {question}

NMC OFFICIAL'S EXPECTED BASIS: {expected}

SOURCE DOCUMENTS (actual corpus pages):
{context_block}

INSTRUCTIONS:
1. Write a comprehensive, factually accurate answer to the question using ONLY information from the source documents above.
2. Include specific details: regulation names, dates, section numbers, fee amounts, requirements, and procedures that are mentioned in the sources.
3. The answer should be 150-400 words — detailed enough to be a complete reference but not padded.
4. If the Expected Basis names a specific regulation/date, make sure your answer references that regulation.
5. Do NOT invent or hallucinate any information. If the source documents don't contain enough information for a complete answer, state what IS available and note the gap.
6. Write in a clear, factual style appropriate for regulatory information.

GOLD REFERENCE ANSWER:"""

    from langchain_core.messages import HumanMessage
    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content.strip()


def main():
    import openpyxl

    maps = CC.corpus_stem_map()
    page_cache = {}

    wb = openpyxl.load_workbook(C.SOURCE_XLSX, data_only=True)
    ws = wb[wb.sheetnames[0]]

    # Load all queries
    queries = []
    for r in range(3, ws.max_row + 1):
        q = ws.cell(r, C.COL_QUERY).value
        if not q or not str(q).strip():
            break
        queries.append({
            'tc_no': str(ws.cell(r, C.COL_TC).value).strip(),
            'question': str(q).strip(),
            'expected': str(ws.cell(r, C.COL_EXPECTED).value or '').strip(),
            'bot_answer': str(ws.cell(r, C.COL_DETAILED).value or '').strip(),
        })

    print(f'Building golden dataset for {len(queries)} queries...')

    llm = C.get_bedrock_chat(temperature=0.0)
    golden = []

    for i, q in enumerate(queries):
        tc = q['tc_no']
        print(f'  [{i+1}/{len(queries)}] {tc}: {q["question"][:60]}...')

        # Handle "not relevant" cases with pre-written answers
        if tc in NOT_RELEVANT_ANSWERS:
            gold = NOT_RELEVANT_ANSWERS[tc]
            sources = ['NMC Act 2019 (supersedes MCI)']
            print(f'         -> not-relevant (pre-written)')
        elif q['expected'].lower().startswith('the question is incomplete'):
            gold = (
                "The question is incomplete as it does not specify which Schedule is being referred to. "
                "Without knowing the specific Act or regulation whose Schedule is in question, "
                "a definitive answer about Part I and Part II categories cannot be provided. "
                "The question should be reframed to specify the relevant regulation."
            )
            sources = ['(question incomplete - no specific source)']
            print(f'         -> incomplete question (pre-written)')
        else:
            # Gather source pages and synthesize
            source_pages, sources = gather_source_pages(
                tc, q['question'], q['bot_answer'], q['expected'], maps, page_cache
            )
            if not source_pages:
                print(f'         -> WARNING: no source pages found, using expected as-is')
                gold = q['expected'] if q['expected'] else '(no reference available)'
            else:
                gold = synthesize_gold_answer(q['question'], q['expected'], source_pages, llm)
                time.sleep(0.5)  # rate limit courtesy
            print(f'         -> {len(gold)} chars from {len(sources)} source pages')

        golden.append({
            'tc_no': tc,
            'question': q['question'],
            'ground_truth': gold,
            'source_pages': '; '.join(sources[:10]),
        })

    # Write CSV
    with open(OUT_CSV, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['tc_no', 'question', 'ground_truth', 'source_pages'])
        w.writeheader()
        w.writerows(golden)
    print(f'\nWrote -> {OUT_CSV}')

    # Write JSON for inspection
    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(golden, f, ensure_ascii=False, indent=2)
    print(f'Wrote -> {OUT_JSON}')

    # Preview
    print('\n=== Preview (first 3) ===')
    for g in golden[:3]:
        print(f"\n{g['tc_no']}: {g['question'][:60]}")
        print(f"  Gold: {g['ground_truth'][:150]}...")
        print(f"  Sources: {g['source_pages'][:100]}")


if __name__ == '__main__':
    main()
