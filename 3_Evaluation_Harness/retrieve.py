# -*- coding: utf-8 -*-
"""
Step 2b - Attach retrieved contexts to each row.

Reads artifacts/ragas_input.csv (questions + answers), retrieves the top-k
chunks per question from the FAISS index, and writes
artifacts/ragas_with_contexts.csv with a JSON-encoded `contexts` column.
"""
import csv
import json
from langchain_community.vectorstores import FAISS
from tqdm import tqdm
import config as C


def main():
    if not C.INDEX_DIR.exists():
        raise SystemExit('FAISS index not found - run:  python build_index.py')
    if not C.INPUT_CSV.exists():
        raise SystemExit('Input CSV not found - run:  python prepare_dataset.py')

    embeddings = C.get_bedrock_embeddings()
    vs = FAISS.load_local(str(C.INDEX_DIR), embeddings, allow_dangerous_deserialization=True)

    with open(C.INPUT_CSV, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))

    out = []
    for row in tqdm(rows, desc='retrieving contexts'):
        hits = vs.similarity_search(row['question'], k=C.TOP_K)
        contexts = [h.page_content for h in hits]
        sources = [h.metadata.get('source', '') for h in hits]
        row = dict(row)
        row['contexts'] = json.dumps(contexts, ensure_ascii=False)
        row['context_sources'] = json.dumps(sources, ensure_ascii=False)
        out.append(row)

    fields = ['version', 'tc_no', 'question', 'ground_truth', 'answer', 'contexts', 'context_sources']
    with open(C.WITH_CTX_CSV, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out)
    print(f'Wrote {len(out)} rows with top-{C.TOP_K} contexts -> {C.WITH_CTX_CSV}')


if __name__ == '__main__':
    main()
