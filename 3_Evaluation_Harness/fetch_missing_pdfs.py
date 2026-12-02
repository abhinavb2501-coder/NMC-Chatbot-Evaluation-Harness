# -*- coding: utf-8 -*-
"""
Fetch any cited PDFs that are missing from the local corpus and extract them into
nmc-chatbot-data/extracted-text/<stem>.md using the same ">>> PageNumber N"
page-marker format as the rest of the corpus.

Scans the bot answers in ragas_input.csv, resolves each citation against the
corpus, downloads the unresolved ones, and writes per-page markdown. Re-run
cited_contexts.py afterwards to pick them up.
"""
import csv
import sys
import urllib.request
from io import BytesIO

from pypdf import PdfReader
import config as C
import cited_contexts as CC

HEADERS = {'User-Agent': 'Mozilla/5.0 (NMC-RAGAS-corpus-fetch)'}


def collect_missing():
    """return {stem: url} for citations whose doc is not in the corpus."""
    maps = CC.corpus_stem_map()
    missing = {}
    with open(C.INPUT_CSV, newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            for m in CC.URL_RE.finditer(row['answer']):
                url = m.group(1)
                stem = CC.stem_from_url(url)
                if CC.resolve_file(stem, maps) is None:
                    missing.setdefault(stem, url)
    return missing


def pdf_to_pages_md(data):
    reader = PdfReader(BytesIO(data))
    out = []
    for i, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or '').strip()
        out.append(f'>>> PageNumber {i}\n{text}')
    return '\n'.join(out), len(reader.pages)


def safe_name(stem):
    # corpus uses the raw (decoded) filename as the stem
    return stem + '.md'


def main():
    missing = collect_missing()
    if not missing:
        print('No missing cited PDFs - corpus already covers every citation.')
        return
    print(f'{len(missing)} document(s) to fetch:')
    ok, fail = 0, 0
    for stem, url in sorted(missing.items()):
        dest = C.CORPUS_DIR / safe_name(stem)
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            md, npages = pdf_to_pages_md(data)
            if not md.strip():
                raise RuntimeError('no extractable text (scanned image PDF?)')
            dest.write_text(md, encoding='utf-8')
            print(f'  OK   {stem}  ({npages} pages, {len(data)} bytes) -> {dest.name}')
            ok += 1
        except Exception as e:
            print(f'  FAIL {stem}: {type(e).__name__} {str(e)[:120]}')
            print(f'       url: {url}')
            fail += 1
    print(f'\nFetched {ok}, failed {fail}. Re-run: python cited_contexts.py')


if __name__ == '__main__':
    main()
