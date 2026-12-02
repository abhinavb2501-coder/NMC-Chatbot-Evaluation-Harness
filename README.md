# NMC AI Chatbot — Testing & Evaluation

Workspace for testing and evaluating the National Medical Commission (NMC) AI Chatbot.

## Folder map

| Folder | Contents |
|---|---|
| **1_Source_Sheets/** | The official NMC testing sheets (V3.1, V3.2, V3.3), the BRD, and the sample-question reference. These hold the approved queries + expected responses authored by NMC officials. **Source of truth — do not edit the query/expected columns.** |
| **2_Reports/** | All generated deliverables: the RAGAS Scores workbook, the Developer & Management report (`.docx`/`.pdf`/`.md`), and the Evaluation Dashboard (`.html`/`.pdf`). |
| **3_Evaluation_Harness/** | The RAGAS evaluation code (judge = Claude on AWS Bedrock, local retriever). See its own `README.md` for the run steps. |
| **4_Corpus_Data/** | The document corpus the chatbot draws on: `nmc-chatbot-data/extracted-text/` (markdown used by the retriever), `NMC ingested_data/` (source PDFs), `extracted_text/` (older text extraction). |
| **5_Archive/** | Superseded / historical files (old evaluations, early response sheets, screenshots, the V3.3-sheet generator). |
| **.venv/** | Python environment for the harness. |

## What has been done (V3.3)

- Built a RAGAS evaluation harness on AWS Bedrock (Claude 3.5 Sonnet judge, Titan embeddings).
- Grounded **faithfulness** against the chatbot's own cited source pages (148/155 cited pages located locally).
- Produced a per-question scores workbook, a plain-language stakeholder report, and an HTML/PDF dashboard.

## Two open developer requests (V3.3)

1. **Defect re-validation** (V3.1 / V3.2 defects marked fixed) — tracked in the V3.3 sheet.
2. **Structured consistency report** — run each approved query across **multiple sessions, time slots, and users**, and evaluate response correctness, citation relevance, source-document accuracy, and format compliance. The harness supports this via `run_sessions.py` (see `3_Evaluation_Harness/README.md` → "Multi-session validation").
