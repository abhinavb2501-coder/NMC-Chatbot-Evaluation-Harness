# -*- coding: utf-8 -*-
"""
Step 2 (BEST mode) - Build contexts from the bot's OWN cited sources.

Instead of rebuilding retrieval, we parse each bot response for its citations
( [Title](.../FILE.pdf) (Page N) ) and pull the EXACT cited page text from the
local corpus (markdown files carry ">>> PageNumber N" markers). RAGAS faithfulness
then measures whether the answer's claims are actually supported by the very pages
the bot cited - directly catching wrong-document / suspended-clause / wrong-date
defects.

Rows whose answer has no resolvable citation (e.g. correct "not relevant"
refusals) fall back to top-k semantic retrieval so they still get contexts.

Output: artifacts/ragas_with_contexts.csv (+ a coverage report).
"""
import csv
import re
import json
from urllib.parse import unquote
import config as C

# Match a markdown-linked URL terminated at ".pdf" (handles parentheses INSIDE the
# url, e.g. document%20(62).pdf, which a naive [^)]+ pattern truncates). The page
# reference that follows in a separate "(Page N)" is captured by scanning ahead.
URL_RE = re.compile(r'\]\(\s*(https?://\S+?\.pdf)', re.I)
PAGE_AHEAD = re.compile(r'\s*\(?\s*Pages?\s*([\d,\-\s]+)', re.I)
PAGE_NUMS = re.compile(r'\d+')


def _norm(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def corpus_stem_map():
    """Return matchers over every corpus file:
       exact  : lowercased stem -> Path
       norm   : alnum-only stem -> Path
       normed : list of (alnum-only stem, Path) for prefix fallback
    """
    exact, norm, normed = {}, {}, []
    for fp in C.CORPUS_DIR.glob(C.CORPUS_GLOB):
        exact[fp.stem.lower()] = fp
        n = _norm(fp.stem)
        norm[n] = fp
        normed.append((n, fp))
    return {'exact': exact, 'norm': norm, 'normed': normed}


def resolve_file(stem, maps):
    """Resolve a cited filename stem to a corpus Path, tolerating trailing spaces
    and suffixes like _compressed / _origin / _merged."""
    s = stem.lower()
    if s in maps['exact']:
        return maps['exact'][s]
    n = _norm(stem)
    if n in maps['norm']:
        return maps['norm'][n]
    # prefix fallback: corpus stem starts with the cited stem (or vice-versa)
    cands = [fp for cn, fp in maps['normed'] if cn.startswith(n) or n.startswith(cn)]
    if len(cands) == 1:
        return cands[0]
    if cands:                       # pick the closest by length
        return min(cands, key=lambda fp: abs(len(_norm(fp.stem)) - len(n)))
    return None


def stem_from_url(url):
    base = url.split('?')[0].rstrip('/').rsplit('/', 1)[-1]
    base = unquote(base)
    if base.lower().endswith('.pdf'):
        base = base[:-4]
    if base.lower().endswith('.md'):
        base = base[:-3]
    return base.strip()


def load_pages(fp):
    """return {page_int: text} using '>>> PageNumber N' markers."""
    pages, cur, buf = {}, None, []
    for line in fp.read_text(encoding='utf-8', errors='ignore').splitlines():
        mk = re.match(r'^>>> PageNumber (\d+)', line)
        if mk:
            if cur is not None:
                pages[cur] = '\n'.join(buf).strip()
            cur = int(mk.group(1))
            buf = []
        else:
            buf.append(line)
    if cur is not None:
        pages[cur] = '\n'.join(buf).strip()
    return pages


def cited_contexts_for(answer, maps, page_cache, missing_log=None):
    contexts, resolved, missed = [], 0, 0
    seen = set()
    for m in URL_RE.finditer(answer):
        url = m.group(1)
        stem = stem_from_url(url)
        # page reference sits just after the closing ")" of the link
        tail = answer[m.end(): m.end() + 30]
        pm = PAGE_AHEAD.match(answer[m.end():]) or PAGE_AHEAD.search(tail)
        pagestr = pm.group(1) if pm else ''
        fp = resolve_file(stem, maps)
        if not fp:
            missed += 1
            if missing_log is not None:
                missing_log.add(stem)
            continue
        if fp not in page_cache:
            page_cache[fp] = load_pages(fp)
        pages = page_cache[fp]
        nums = [int(x) for x in PAGE_NUMS.findall(pagestr or '')]
        if not nums:                       # cited a doc without a page -> use whole doc (capped)
            nums = sorted(pages)[:2]
        for n in nums:
            key = (fp.name, n)
            if key in seen:
                continue
            seen.add(key)
            txt = pages.get(n)
            if not txt and pages:                       # cited page out of range ->
                nearest = min(pages, key=lambda p: abs(p - n))   # nearest real page
                txt = pages.get(nearest, '')
            if txt:
                contexts.append(f'[{fp.name} p.{n}] {txt}'[:6000])
                resolved += 1
            else:
                missed += 1
    return contexts, resolved, missed


def main():
    maps = corpus_stem_map()
    page_cache = {}
    missing_log = set()

    with open(C.INPUT_CSV, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))

    # lazy semantic fallback
    vs = None

    out = []
    tot_resolved = tot_missed = n_fallback = 0
    for row in rows:
        ctxs, resolved, missed = cited_contexts_for(row['answer'], maps, page_cache, missing_log)
        tot_resolved += resolved
        tot_missed += missed
        sources = 'cited'
        if not ctxs:
            # fallback: semantic retrieval so the row still has contexts
            if vs is None:
                from langchain_community.vectorstores import FAISS
                vs = FAISS.load_local(str(C.INDEX_DIR), C.get_bedrock_embeddings(),
                                      allow_dangerous_deserialization=True)
            hits = vs.similarity_search(row['question'], k=C.TOP_K)
            ctxs = [h.page_content for h in hits]
            sources = 'semantic-fallback'
            n_fallback += 1
        row = dict(row)
        row['contexts'] = json.dumps(ctxs, ensure_ascii=False)
        row['context_mode'] = sources
        out.append(row)

    fields = ['version', 'tc_no', 'question', 'ground_truth', 'answer', 'contexts', 'context_mode']
    with open(C.WITH_CTX_CSV, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out)

    print(f'Wrote {len(out)} rows -> {C.WITH_CTX_CSV}')
    print(f'  citation-grounded rows : {len(out) - n_fallback}')
    print(f'  semantic-fallback rows : {n_fallback}  (no resolvable citation - e.g. refusals)')
    print(f'  cited pages resolved   : {tot_resolved}')
    print(f'  citations missed       : {tot_missed}  (doc not in local corpus)')
    if missing_log:
        print('  genuinely-missing docs :')
        for s in sorted(missing_log):
            print('     -', s)


if __name__ == '__main__':
    main()
