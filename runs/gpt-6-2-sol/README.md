# Titan on LongMemEval-S: GPT-6.2 Sol reader

## Headline
- **Rubric score: 467/500 (93.4%)**
- **Strict delivery: 467/500 (93.4%)**. Zero answers needed format recovery, and none were malformed (every `delivery-provenance.json` has no recovery fields; `readers.log`: 0 errors).
- Caveat: **GPT-6.2 Sol also served as the judge, so it graded its own answers.**

## Per-category
| Category | n | Correct | R5 baseline column |
|---|---:|---:|---:|
| knowledge-update | 78 | 76 | 77 |
| multi-session | 133 | 116 | 120 |
| single-session-assistant | 56 | 56 | 56 |
| single-session-preference | 30 | 29 | 29 |
| single-session-user | 70 | 67 | 69 |
| temporal-reasoning | 133 | 123 | 126 |
| **Total** | **500** | **467** | **477** |

Recomputed from `results.csv`; matches `summary.json` and `../../COMPARISON.md`.

## Setup
- Reader: GPT-6.2 Sol, high effort, via `codex exec` (`readers_codex.py`). One attempt per case, no semantic retries.
- Tools: case-bound Titan `search`, `scene`, `recent` (`mcp_server.py`). Mean 12.03 tool calls and mean 35.7 s (median 31.8 s, p95 62.5 s) per question.
- Memory: frozen R5 Titan stores (459-file code manifest, see `preflight.json`). The stores are deliberately **not** in this repo.
- Judge: GPT-6.2 Sol, high effort, frozen official LongMemEval rubric (`grade.py`, `run/evaluation/`).
- Tokens (from `summary.json`): 82.4M input, 0.49M output.

## What the baseline column is
`results.csv` and `summary.json` reuse the template field names: `claude_label` / `claude_correct` is **this reader (GPT-6.2 Sol)**, not Claude. `r5_label` / `r5_correct` (477/500) is the original R5 answers, graded by the judge recorded as `baseline_judge: "gpt-6-astra high"` in `summary.json`. `COMPARISON.md` describes its R5 baseline row as GPT-6.1 Sol re-graded with the GPT-6.2 Sol judge. I could not tell from this folder whether the 477 is that re-grade or the original grading. Treat the 477 as "R5 baseline" and check `../../COMPARISON.md` before citing it.
`rubric_gains: 5` and `rubric_losses: 15` are this reader vs that baseline (467 = 477 + 5 - 15).

## Notes and caveats
- **`summary.json` `reader` block is stale.** It says `claude-opus-5-5` / high, but the per-case `delivery-provenance.json` files record `requested_model: gpt-6.2-sol`, effort high. Trust the per-case receipts. `judge` is correct (gpt-6.2-sol).
- `summary.json` shows `administrative_zero: 1` under multi-session while `reader_failures` is 0. I did not trace where that field comes from.
- `claude_generation_usage.cost_usd` is 0 and `reasoning_output_tokens` is 0 in the receipts, so these fields are not informative for this route.
- R5 was tuned on these 500 cases, so this is a development-set score. Source audit (strict evidentiary credit) was not run.
- Paths were scrubbed to `<workspace>/`, `~`, `<user>`.

## How to inspect a case
Case `run/case-NNN/`:
- `answer.json`: final answer, citations, uncertainty
- `question.json`: the question; `prompt.txt` / `reader-prompt.txt`: what the reader saw
- `rawfinal.txt`: raw final message from the reader
- `tools.jsonl.gz`: Titan tool trace; `events.jsonl.gz`: codex event log
- `delivery-provenance.json`: model, effort, tokens, tool calls, wall seconds

```
cat run/case-000/answer.json
gunzip -c run/case-000/tools.jsonl.gz | head
```
Per-case verdicts: [CASES.md](CASES.md) (incorrect cases listed first).

## Folder guide
- `results.csv`, `summary.json`: scores. `CASES.md`: per-case table.
- `run/case-NNN/`: per-case artifacts. `run/evaluation/`: rubric inputs, outputs, labels, freeze manifests, ledger, attempts. `run/frozen/SKILL.md`: the workflow skill given to the reader.
- `prepare.py`, `readers_codex.py`, `mcp_server.py`, `recover_json_output.py`, `grade.py`, `spend_gate.py`, `source_evidence.py`, `settings.py`: harness scripts (these are shared across readers and the `settings.py`/`prepare.py` paths reference the original workspace, so they are for reading, not re-running).
- `preflight.json`: code/skill/store hashes. `readers.log`, `grade.log`: run logs.

Back to the [top-level README](../../README.md).
