"""Grade completed answers after a Gemini billing interruption."""
import csv
import json
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

import grade
from harness import evaluate_next as frozen
from harness.audit_stores import sha
from settings import BASELINE, ROOT, SOURCE
from verify import verify_case

PARTIAL = ROOT / 'partial'
RUN = ROOT / 'run'


def available_batches():
    gate = frozen.load(ROOT / 'preflight.json')['stores']
    gold = frozen.load(BASELINE / 'private/scorer.json')
    render = frozen.renderer(BASELINE)
    historical = SOURCE / 'run/evaluation'
    frozen.verify_freeze(historical, 'rubric-input-freeze.json')
    frozen.verify_freeze(historical, 'rubric-label-freeze.json')
    old_ledger = frozen.load(historical / 'rubric-ledger.json')
    old = frozen.load(historical / 'rubric-labels.json')['cases']
    batches = defaultdict(list)
    metadata = []
    for i, (row, g, previous, label) in enumerate(zip(gate, gold, old_ledger, old, strict=True)):
        cid = f'case-{i:03}'
        if cid != row['caseid'] or cid != g['caseid'] or cid != previous['caseid'] or cid != label['caseid']:
            raise ValueError(f'Unexpected original index at {i}')
        case = RUN / cid
        receipt = case / 'delivery-provenance.json'
        if not receipt.exists() or frozen.load(receipt)['error']:
            continue
        verify_case(row)
        question = frozen.load(case / 'question.json')['question']
        match = render(g['question_type'], question, g['answer'], previous['hypothesis'],
                       abstention='_abs' in g['question_id'])
        if match != previous['prompt']:
            raise ValueError(f'Frozen rubric changed for {cid}')
        hyp = frozen.hypothesis(frozen.load(case / 'answer.json'))
        prompt = render(g['question_type'], question, g['answer'], hyp, abstention='_abs' in g['question_id'])
        batches[i // 10].append({'caseid': cid, 'prompt': prompt})
        metadata.append({'caseid': cid, 'question_id': g['question_id'], 'category': g['question_type'],
                         'r5_label': label['label'], 'neon_answer_sha256': sha(case / 'answer.json')})
    return batches, metadata


def main():
    batches, metadata = available_batches()
    grade.OUT = PARTIAL
    paths = []
    for number, batch in sorted(batches.items()):
        path = PARTIAL / 'rubric-inputs' / f'batch-{number:03}.json'
        if path.exists():
            if frozen.load(path) != batch:
                raise ValueError(f'Existing partial batch differs: {path}')
        else:
            frozen.write(path, batch)
        paths.append(path)
    meta = PARTIAL / 'case-metadata.json'
    if not meta.exists():
        frozen.write(meta, metadata)
    elif frozen.load(meta) != metadata:
        raise ValueError('Saved partial grading set differs')
    with ThreadPoolExecutor(max_workers=4) as pool:
        outcome = list(pool.map(lambda path: grade.exec_judge(path, 'rubric'), paths))
    accepted = sum(outcome)
    if accepted != len(paths):
        raise RuntimeError(f'{accepted}/{len(paths)} valid partial judge batches; preserve and retry transport failures')
    labels = {}
    for input_path in paths:
        batch = frozen.load(input_path)
        name = input_path.stem
        path = PARTIAL / 'rubric-outputs' / input_path.name
        attempts = list((PARTIAL / 'rubric-attempts' / name).glob('attempt-*'))
        final = sorted(attempts)[-1] / 'rawfinal.txt'
        judged = grade.parse(final.read_text(), batch, 'rubric')
        if judged != frozen.load(path):
            raise ValueError(f'Partial grade mismatch at {name}')
        for label in judged:
            labels[label['caseid']] = label['label']
    category = defaultdict(Counter)
    for row in metadata:
        row['neon_label'] = labels[row['caseid']]
        category[row['category']].update({'n': 1, 'neon_correct': row['neon_label'] == 'yes',
                                          'r5_correct': row['r5_label'] == 'yes'})
    n = len(metadata)
    neon = sum(row['neon_label'] == 'yes' for row in metadata)
    baseline = sum(row['r5_label'] == 'yes' for row in metadata)
    report = {'status': 'partial_billing_cap', 'target_cases': 500, 'graded_cases': n,
              'missing_cases': 500 - n, 'neon_correct': neon, 'r5_same_cases_correct': baseline,
              'neon_accuracy': neon / n, 'r5_same_cases_accuracy': baseline / n,
              'neon_gains': sum(r['neon_label'] == 'yes' and r['r5_label'] == 'no' for r in metadata),
              'neon_losses': sum(r['neon_label'] == 'no' and r['r5_label'] == 'yes' for r in metadata),
              'reader': {'model': 'gemini-4-neon', 'thinking': 'HIGH'},
              'judge': {'model': grade.JUDGE, 'reasoning': grade.EFFORT},
              'historical_judge': {'model': 'gpt-6-astra', 'reasoning': 'high'},
              'rubric_batches': len(paths), 'full_rubric_batches': sum(len(b) == 10 for b in batches.values()),
              'by_category': category}
    (PARTIAL / 'summary.json').write_text(json.dumps(report, indent=2) + '\n')
    with (PARTIAL / 'results.csv').open('w') as f:
        writer = csv.DictWriter(f, metadata[0].keys())
        writer.writeheader()
        writer.writerows(metadata)
    lines = ['# Partial LongMemEval-S result', '',
             f'GPT-6.2 Sol graded {n} completed Gemini 4 Neon answers using the official LongMemEval rubric. '
             'Google paused the remaining Gemini requests when the billing account reached its monthly spending cap.',
             '', '| Reader | Correct on the same saved cases |',
             '| --- | ---: |',
             f'| Gemini 4 Neon, High thinking | {neon}/{n} ({100 * neon / n:.1f}%) |',
             f'| Historical GPT-6.1 Sol, High reasoning | {baseline}/{n} ({100 * baseline / n:.1f}%) |', '',
             f'These are the {n} cases completed before the billing interruption. The run still needs {500 - n} cases. '
             'The historical labels came from GPT-6 Astra with High reasoning. The strict source audit is pending.',
             '', '[Per-case results](results.csv) · [Machine-readable summary](summary.json)']
    (PARTIAL / 'RESULTS.md').write_text('\n'.join(lines) + '\n')
    print(json.dumps(report, indent=2), flush=True)


if __name__ == '__main__':
    main()
