# RAGAS Evaluation Harness — NMC AI Chatbot V3.3

Automated, quantitative evaluation of the chatbot's V3.3 responses using
[RAGAS](https://docs.ragas.io). The **judge LLM and the embeddings both run on
AWS Bedrock** (your enterprise credentials); the retriever is built **locally**
over the ingested document corpus, so no document text leaves your AWS account.

The queries and expected answers come **verbatim** from the V3.3 re-validation
workbook authored by NMC officials — nothing is reworded.

> Paths are relative to the project layout: source sheets in `../1_Source_Sheets`,
> reports written to `../2_Reports`, corpus in `../4_Corpus_Data` (see `config.py`).

---

## Multi-session validation (developer-requested methodology)

The developer asked for a structured report running each approved query across
**multiple sessions, time-slots, and users**, scored on response correctness,
citation relevance, source-document accuracy, and format compliance. That is a
separate flow from the single-response evaluation above:

```bash
# A. Generate the input template (32 approved queries x N session slots)
RAGAS_SESSIONS=3 python make_sessions_template.py     # -> artifacts/sessions_input.csv

# B. Paste the chatbot's answers into sessions_input.csv:
#    one row per (query, session_id, time_slot, user); fill brief_response
#    and (optionally) detailed_response.

# C. Score every response and aggregate per-query consistency
python run_sessions.py
```

Outputs:
- `artifacts/sessions_results.csv` — every response with its scores
- `../2_Reports/NMC Chatbot V3.3 - Multi-Session Consistency Report.xlsx`
  — **Per-Query Summary** (correctness, citation relevance, source accuracy,
  format pass-rate, cross-session response similarity, CONSISTENT/VARIES verdict)
  and **Per-Response Detail**.

How the developer's four criteria are measured:

| Criterion | Measure |
|---|---|
| Response correctness | `faithfulness` — claims grounded in the bot's own cited pages |
| Citation relevance | reference-free `context_precision` |
| Source document accuracy | share of citations whose document + page exist in the corpus |
| Format compliance | brief answer is concise (≤ `RAGAS_CONCISE_MAX_WORDS`, default 160) **and** cites ≥1 source |
| *Consistency across sessions* | per-query faithfulness spread + mean pairwise answer similarity (embeddings) → CONSISTENT / VARIES |

---

## What gets measured

| Metric | What it checks | Needs reference? |
|---|---|---|
| **faithfulness** | Is every claim in the answer grounded in the retrieved source chunks? (hallucination detector) | no |
| **answer_relevancy** | Does the answer actually address the question asked? | no |
| **context_precision** | Are the retrieved chunks relevant / ranked well? | yes* |
| **context_recall** | Did retrieval surface everything the reference answer needs? | yes |
| **answer_correctness** | Factual + semantic agreement between the answer and the reference | yes |

\* For rows **without** a content reference (most of the V3.2 style cases), a
reference-free variant of context precision is used instead, and the
reference-only metrics are skipped automatically.

Scores are 0–1 (higher = better). The output workbook colours each cell
green ≥ 0.8, amber ≥ 0.6, red < 0.6.

---

## One-time setup

```bash
cd ragas_eval
python3 -m venv .venv-ragas && source .venv-ragas/bin/activate
pip install -r requirements.txt

cp .env.example .env          # then edit .env
```

In `.env` set:
- `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` (and `AWS_SESSION_TOKEN` if you use SSO/temporary creds), `AWS_REGION`
- `BEDROCK_JUDGE_MODEL_ID` — the **exact** Claude model id / inference-profile id your enterprise enabled (see Bedrock console → *Model access*)
- `BEDROCK_EMBED_MODEL_ID` — e.g. `amazon.titan-embed-text-v2:0`

> The model ids in `.env.example` are placeholders. Bedrock rejects ids that
> aren't enabled for your account/region, so confirm them first.

---

## Workflow (citation-grounded "best" mode — current)

```bash
# 1. Build the input from the V3.3 workbook (questions + expected + bot answer
#    pulled from the "Bot's Detailed Response" column; set RAGAS_RESPONSE_KIND=brief
#    to score the brief answer instead)
python prepare_dataset.py

# 2. Build the retriever index over the local corpus (ONE-TIME, ~10 min; embeddings
#    are checkpointed to artifacts/embeddings_ckpt.pkl so a restart never re-embeds)
python build_index.py

# 3a. BEST: contexts = the bot's OWN cited source pages (parsed from each answer's
#     [Title](file.pdf)(Page N) citations, pulled from the local corpus by page).
#     Rows with no resolvable citation fall back to semantic retrieval.
python cited_contexts.py
#     If it reports "genuinely-missing docs", pull them into the corpus from the
#     CDN and re-run (extracts to <stem>.md with >>> PageNumber markers):
# python fetch_missing_pdfs.py && python cited_contexts.py
#  -- or --
# 3b. Generic: contexts = top-k semantic retrieval for every row
# python retrieve.py

# 4. Run RAGAS (reference-free; judge=Claude on Bedrock)  ->  results CSV
RAGAS_MODE=reference_free python run_ragas.py

# 5. Build the final interpretable workbook (no judge calls): splits
#    citation-grounded vs refusal rows, flags low-grounding citation defects
python report.py
```

### Why reference-free + citation-grounded

The NMC "Expected Response" cells are terse citation *pointers* ("As per MSMER-2023…"),
not full reference answers. The reference-based metrics (context_recall,
answer_correctness, with-reference context_precision) therefore collapse to ~0 and are
**invalid** here — so we use the reference-free set (faithfulness, answer_relevancy,
reference-free context_precision). `cited_contexts.py` then grounds **faithfulness**
against the *exact pages the bot cited*, which is what NMC's defects are about
(wrong document / suspended clause / wrong date). Set `RAGAS_MODE=full` only when the
ground_truth column holds genuine, complete reference answers.

Outputs:
- `artifacts/ragas_results.csv` — per-row scores
- `../National Medical Commission (NMC) – AI Chatbot Testing V 3.3 (RAGAS Scores).xlsx`
  — colour-coded **RAGAS Scores** sheet + a **Summary** sheet (mean per metric,
  split ALL / V3.1 / V3.2)

`prepare_dataset.py` is safe to re-run — it preserves any answers you have
already pasted.

---

## How answers + contexts are obtained

The chatbot has no API that returns its retrieved chunks, so:
- **answers** are pasted in manually (step 2) from the V3.3 re-test, and
- **contexts** are reconstructed by a local FAISS retriever (`build_index.py`)
  over the same `nmc-chatbot-data/extracted-text` corpus the bot was built on.

This means `faithfulness` / `context_*` measure groundedness against a faithful
rebuild of the source corpus. If the bot later exposes its *own* retrieved
sources, drop them into a `contexts` column and skip `retrieve.py`.

## Notes & caveats

- **V3.2 references**: some V3.2 "expected" cells are QA notes about *length*
  (e.g. "Too long"), not content references. Clear those cells in
  `artifacts/ragas_input.csv` if you want those rows scored with the
  reference-free metrics only.
- **Cost / throttling**: `run_ragas.py` caps Bedrock concurrency at 4 workers
  with retries. Lower `max_workers` in the script if you hit throttling.
- **Tuning retrieval**: `RAGAS_TOP_K`, `RAGAS_CHUNK_SIZE`, `RAGAS_CHUNK_OVERLAP`
  in `.env`. Re-run `build_index.py` after changing chunk settings.

## Files

| File | Purpose |
|---|---|
| `config.py` | paths, model ids, Bedrock client factories |
| `prepare_dataset.py` | V3.3 workbook → `ragas_input.csv` |
| `build_index.py` | corpus → FAISS index (Bedrock embeddings) |
| `retrieve.py` | attach top-k contexts per question |
| `run_ragas.py` | run metrics → results CSV + scores workbook |
| `requirements.txt` / `.env.example` | dependencies / config template |
