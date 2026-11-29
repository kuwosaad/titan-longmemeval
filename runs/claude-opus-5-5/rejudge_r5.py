"""Re-grade R5's original Sol answers with the same GPT-6.2 Sol judge (judge-matched control)."""
import json
from concurrent.futures import ThreadPoolExecutor
import grade
grade.OUT = grade.ROOT / 'r5-rejudge'
batches = sorted((grade.OUT / 'rubric-inputs').glob('batch-*.json'))
assert len(batches) == 50
for attempt in range(3):
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda b: grade.exec_judge(b, 'rubric'), batches))
    if all((grade.OUT / 'rubric-outputs' / b.name).exists() for b in batches):
        break
yes = total = 0
labels = {}
for b in batches:
    for row in json.load(open(grade.OUT / 'rubric-outputs' / b.name)):
        labels[row['caseid']] = row['label']; yes += row['label'] == 'yes'; total += 1
json.dump(labels, open(grade.OUT / 'labels.json', 'w'), indent=1)
print(f'R5 Sol answers re-judged by GPT-6.2 Sol: {yes}/{total}')
