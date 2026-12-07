# LongMemEval-S regrade with GPT-4o

The judge used the official benchmark snapshot, `gpt-4o-2024-08-06`, at temperature zero. It used the upstream answer-check prompts and response scoring. The 6,474 submitted prompts matched the released benchmark’s questions, reference answers and categories. The grader used frozen hypotheses, including uncertainty text where the original grader saw it. It carried forward 26 administrative zeros from the original runs. No readers were rerun.

Agreement is with the original verdict for that same run. The original judge was GPT-6.2 Sol for the eight-reader comparison, Opus cards and Astra, and GPT-6.1 Terra for the Luna arms.

| Run | Correct / 500 | GPT-4o | Both yes | Both no | Yes → no | No → yes | Cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| claude-opus-5-5-cards | 491 | 98.2% | 487 | 7 | 2 | 4 | $0.406963 |
| claude-opus-5-5 | 488 | 97.6% | 482 | 8 | 4 | 6 | $0.439155 |
| gemini-4-neon | 482 | 96.4% | 477 | 15 | 3 | 5 | $0.450265 |
| claude-sonnet-5-5 | 473 | 94.6% | 464 | 23 | 4 | 9 | $0.389190 |
| gpt-6-2-sol | 469 | 93.8% | 461 | 25 | 6 | 8 | $0.266838 |
| deepseek-v4-1-flash | 463 | 92.6% | 455 | 33 | 4 | 8 | $0.555198 |
| glm-5-3 | 461 | 92.2% | 453 | 34 | 5 | 8 | $0.493982 |
| claude-haiku-5-5 | 448 | 89.6% | 439 | 36 | 16 | 9 | $0.474562 |
| gpt-6-1-terra | 453 | 90.6% | 441 | 40 | 7 | 12 | $0.258795 |
| gpt-6-2-astra | 467 | 93.4% | 455 | 20 | 13 | 12 | $0.260423 |
| gpt-6-luna-full | 459 | 91.8% | 452 | 28 | 13 | 7 | $0.271835 |
| gpt-6-luna-baseline | 464 | 92.8% | 453 | 28 | 8 | 11 | $0.237190 |
| gpt-6-luna-no_scene | 438 | 87.6% | 431 | 47 | 15 | 7 | $0.281153 |

The ten-answer pilot cost $0.00767250 and projected $4.83 for all thirteen runs.
Total spend from API token usage was **$4.78554750**. The highest recorded spend plus outstanding request reservations was $4.81650250, below the $15 cap.

Per-category scores and full-precision costs are in [summary.json](summary.json). Each run has a JSONL file with per-question verdicts. [regrade.py](regrade.py) is the runner. [Reference checks](reference-verification.json) record the comparison with the released benchmark.

[Official evaluator](https://github.com/xiaowu0162/LongMemEval/blob/d6dc8b50a2d9ac0c99485ea28fa5755c62414c34/src/evaluation/evaluate_qa.py) · [Released reference data](https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/tree/98d7416) · [OpenAI pricing](https://developers.openai.com/api/docs/models/gpt-4o)
