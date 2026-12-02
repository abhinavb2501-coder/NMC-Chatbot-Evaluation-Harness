# -*- coding: utf-8 -*-
"""
Apply the golden dataset to the RAGAS input, enabling full-mode evaluation.

Reads:
  artifacts/golden_dataset.csv    (tc_no -> ground_truth)
  artifacts/ragas_with_contexts.csv  (existing contexts from cited_contexts.py)

Writes:
  artifacts/ragas_with_contexts.csv  (updated: ground_truth column filled with gold answers)

After running this, set RAGAS_MODE=full and run:  python run_ragas.py
"""
import csv
import config as C

GOLDEN_CSV = C.WORK_DIR / 'golden_dataset.csv'


def main():
    # Load golden answers
    gold = {}
    with open(GOLDEN_CSV, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            gold[r['tc_no']] = r['ground_truth']
    print(f'Loaded {len(gold)} golden reference answers.')

    # Update the contexts CSV
    with open(C.WITH_CTX_CSV, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))

    updated = 0
    for row in rows:
        tc = row['tc_no']
        if tc in gold:
            row['ground_truth'] = gold[tc]
            updated += 1

    fields = list(rows[0].keys())
    with open(C.WITH_CTX_CSV, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    print(f'Updated {updated}/{len(rows)} rows with gold reference answers -> {C.WITH_CTX_CSV}')
    print(f'\nTo run full evaluation:')
    print(f'  RAGAS_MODE=full python3 run_ragas.py')


if __name__ == '__main__':
    main()
