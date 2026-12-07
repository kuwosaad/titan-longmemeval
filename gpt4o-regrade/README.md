# LongMemEval-S GPT-4o regrade

This directory contains 6,500 verdicts across 13 Titan runs. The regrade used saved hypotheses and carried forward 26 administrative zeros from the original runs. See [results](results.md), [per-category scores](summary.json), and the [request cost ledger](requests.jsonl).

The judge was `gpt-4o-2024-08-06` with temperature zero. The runner uses the original LongMemEval answer-check prompts and scoring rule. [Official evaluator at revision `d6dc8b50a2d9ac0c99485ea28fa5755c62414c34`](https://github.com/xiaowu0162/LongMemEval/blob/d6dc8b50a2d9ac0c99485ea28fa5755c62414c34/src/evaluation/evaluate_qa.py) · [Upstream license](LICENSE-LongMemEval)

From the repository root, check the saved inputs with Python 3.10 or later:

```sh
python3 gpt4o-regrade/regrade.py --repo "$PWD" --prepare-only
```

For a fresh regrade, make `OPENAI_API_KEY` available in the environment through your secret manager. Your OpenAI project needs access to the exact judge snapshot. Run the script from a new output directory so the published receipts remain intact:

```sh
output=$(mktemp -d)
cp gpt4o-regrade/regrade.py gpt4o-regrade/official_evaluate_qa.py "$output/"
python3 "$output/regrade.py" --repo "$PWD"
```

The original run cost **$4.78554750** at standard token rates, including a **$0.00767250** ten-answer pilot. The runner checks the pilot projection and enforces a $15 cap with per-request reservations.
