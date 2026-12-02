# -*- coding: utf-8 -*-
"""Central configuration + Bedrock client factory for the RAGAS harness."""
import os
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:                                   # dotenv only needed for the Bedrock steps
    def load_dotenv(*a, **k):
        return False

# Paths -----------------------------------------------------------------------
HERE = Path(__file__).resolve().parent                # 3_Evaluation_Harness/
ROOT = HERE.parent                                    # the "NMC Chatbot" folder
SOURCE_DIR = ROOT / '1_Source_Sheets'
REPORTS_DIR = ROOT / '2_Reports'
CORPUS_ROOT = ROOT / '4_Corpus_Data'
load_dotenv(HERE / '.env')

# Source workbook (queries + expected answers + the bot's re-test responses)
SOURCE_XLSX = SOURCE_DIR / 'National Medical Commission (NMC) – AI Chatbot Testing V 3.3.xlsx'

# Column layout of the V3.3 "Test Cases" sheet (row 2 = header, data from row 3):
#   1 TC No. | 2 Query | 3 Expected | 4 NMC prev remarks | 5 Prev status |
#   6 Prev QA remarks | 7 Bot's Brief Response | 8 Bot's Detailed Response | ...
COL_TC, COL_QUERY, COL_EXPECTED = 1, 2, 3
COL_BRIEF, COL_DETAILED = 7, 8
# Which bot response to evaluate: 'detailed' (full answer) or 'brief'
RESPONSE_KIND = os.getenv('RAGAS_RESPONSE_KIND', 'detailed')
RESPONSE_COL = COL_BRIEF if RESPONSE_KIND == 'brief' else COL_DETAILED

# Local ingested corpus used to build the retriever
CORPUS_DIR = CORPUS_ROOT / 'nmc-chatbot-data' / 'extracted-text'   # 794 markdown files
CORPUS_GLOB = '*.md'

# Working artifacts
WORK_DIR = HERE / 'artifacts'
INDEX_DIR = WORK_DIR / 'faiss_index'
INPUT_CSV = WORK_DIR / 'ragas_input.csv'         # questions + ground_truth + blank answer
FILLED_CSV = WORK_DIR / 'ragas_input.csv'        # same file, answers filled in by tester
WITH_CTX_CSV = WORK_DIR / 'ragas_with_contexts.csv'
RESULTS_CSV = WORK_DIR / 'ragas_results.csv'
RESULTS_XLSX = REPORTS_DIR / 'National Medical Commission (NMC) – AI Chatbot Testing V 3.3 (RAGAS Scores).xlsx'

# Models / region -------------------------------------------------------------
AWS_REGION = os.getenv('AWS_REGION', 'us-east-1')
JUDGE_MODEL_ID = os.getenv('BEDROCK_JUDGE_MODEL_ID', 'us.anthropic.claude-3-5-sonnet-20241022-v2:0')
EMBED_MODEL_ID = os.getenv('BEDROCK_EMBED_MODEL_ID', 'amazon.titan-embed-text-v2:0')

# Retriever -------------------------------------------------------------------
TOP_K = int(os.getenv('RAGAS_TOP_K', '5'))
CHUNK_SIZE = int(os.getenv('RAGAS_CHUNK_SIZE', '1200'))
CHUNK_OVERLAP = int(os.getenv('RAGAS_CHUNK_OVERLAP', '150'))

WORK_DIR.mkdir(exist_ok=True)


# Bedrock factories -----------------------------------------------------------
def get_bedrock_chat(temperature: float = 0.0):
    """LangChain chat model backed by Bedrock (used as the RAGAS judge)."""
    from langchain_aws import ChatBedrockConverse
    return ChatBedrockConverse(
        model=JUDGE_MODEL_ID,
        region_name=AWS_REGION,
        temperature=temperature,
        max_tokens=4096,
    )


def get_bedrock_embeddings():
    """LangChain embeddings backed by Bedrock (retriever + RAGAS metrics)."""
    from langchain_aws import BedrockEmbeddings
    return BedrockEmbeddings(
        model_id=EMBED_MODEL_ID,
        region_name=AWS_REGION,
    )
