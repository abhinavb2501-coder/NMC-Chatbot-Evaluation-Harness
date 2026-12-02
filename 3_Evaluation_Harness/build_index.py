# -*- coding: utf-8 -*-
"""
Step 2a - Build (once) a FAISS index over the local ingested corpus.

The corpus is large (~44k chunks), and Bedrock Titan embeds one input per call,
so we embed CONCURRENTLY (thread pool + exponential backoff on throttling) and
then assemble the FAISS index from the precomputed vectors. The index is cached
under artifacts/faiss_index so this only runs once.
"""
import os
import json
import time
import random
import pickle
import threading
from concurrent.futures import ThreadPoolExecutor

import boto3
from botocore.config import Config as BotoConfig
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from tqdm import tqdm

import config as C

MAX_WORKERS = int(os.getenv('RAGAS_EMBED_WORKERS', '16'))
MAX_RETRIES = 8

_local = threading.local()


def _client():
    if not hasattr(_local, 'rt'):
        _local.rt = boto3.client(
            'bedrock-runtime', region_name=C.AWS_REGION,
            config=BotoConfig(retries={'max_attempts': 0}, read_timeout=60, connect_timeout=10),
        )
    return _local.rt


def embed_one(text):
    body = json.dumps({'inputText': text[:40000]})
    for attempt in range(MAX_RETRIES):
        try:
            resp = _client().invoke_model(modelId=C.EMBED_MODEL_ID, body=body)
            return json.loads(resp['body'].read())['embedding']
        except Exception as e:
            name = type(e).__name__
            if 'Throttl' in name or 'TooManyRequests' in str(e) or 'ServiceUnavailable' in name:
                time.sleep(min(30, 2 ** attempt) + random.random())
                continue
            if attempt < 3:
                time.sleep(1 + attempt)
                continue
            raise
    raise RuntimeError('embedding failed after retries')


def load_chunks():
    files = sorted(C.CORPUS_DIR.glob(C.CORPUS_GLOB))
    if not files:
        raise SystemExit(f'No corpus files matched {C.CORPUS_DIR}/{C.CORPUS_GLOB}')
    docs = []
    for fp in tqdm(files, desc='loading corpus'):
        try:
            loaded = TextLoader(str(fp), encoding='utf-8').load()
        except Exception:
            continue
        for d in loaded:
            d.metadata['source'] = fp.name
        docs.extend(loaded)
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=C.CHUNK_SIZE, chunk_overlap=C.CHUNK_OVERLAP,
        separators=['\n## ', '\n### ', '\n\n', '\n', '. ', ' ', ''],
    )
    chunks = splitter.split_documents(docs)
    print(f'{len(docs)} documents -> {len(chunks)} chunks', flush=True)
    return chunks


CKPT = C.WORK_DIR / 'embeddings_ckpt.pkl'


def main():
    # Resume from checkpoint if embeddings were already computed in a prior run.
    if CKPT.exists():
        print(f'Loading embedding checkpoint -> {CKPT}', flush=True)
        with open(CKPT, 'rb') as f:
            data = pickle.load(f)
        texts, vectors, metas = data['texts'], data['vectors'], data['metas']
        print(f'  {len(texts)} cached embeddings loaded (skipping Bedrock).', flush=True)
    else:
        chunks = load_chunks()
        texts = [c.page_content for c in chunks]
        metas = [c.metadata for c in chunks]
        vectors = [None] * len(texts)

        print(f'Embedding {len(texts)} chunks via {C.EMBED_MODEL_ID} with {MAX_WORKERS} workers...', flush=True)
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
            futs = {ex.submit(embed_one, t): i for i, t in enumerate(texts)}
            for fut in tqdm(futs, total=len(futs), desc='embedding'):
                i = futs[fut]
                vectors[i] = fut.result()

        # Checkpoint BEFORE assembly so a crash/restart never re-embeds.
        with open(CKPT, 'wb') as f:
            pickle.dump({'texts': texts, 'vectors': vectors, 'metas': metas}, f)
        print(f'Saved embedding checkpoint -> {CKPT}', flush=True)

    print('Assembling FAISS index...', flush=True)
    text_embeddings = list(zip(texts, vectors))
    embeddings = C.get_bedrock_embeddings()        # used for query-time embedding
    vs = FAISS.from_embeddings(text_embeddings, embedding=embeddings, metadatas=metas)
    vs.save_local(str(C.INDEX_DIR))
    print(f'Saved FAISS index ({len(texts)} vectors) -> {C.INDEX_DIR}', flush=True)


if __name__ == '__main__':
    main()
