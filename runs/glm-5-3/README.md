# GLM 5.3 on Titan R5 memories: LongMemEval-S (500 questions)

Back to the repo overview: [../../README.md](../../README.md) (cross-reader table: [../../COMPARISON.md](../../COMPARISON.md)). Per-case table: [CASES.md](CASES.md).

## Headline

| Score | Result |
|---|---|
| Rubric (official LongMemEval rubric, GPT-6.2 Sol high) | **458/500 (91.6%)** |
| Strict delivery (format-recovered answers count as zero) | **120/500 (24.0%)** |

The gap is a delivery-format effect, not a memory or reasoning one. GLM 5.3 usually wrapped its JSON answer block in prose. 370 of 500 finals were recovered by parsing the single fenced JSON block (`recover_json_output.py`), and 338 of those were graded correct. Strict delivery zeroes all 370 (458 - 338 = 120). Five finals were malformed JSON and were never repaired, so they score zero under both scores. Nothing else about the answers is changed by recovery.

## Per-category (rubric)

| Category | Correct / n | Strict |
|---|---:|---:|
| single-session-user | 70/70 | 33 |
| multi-session | 114/133 | 19 |
| single-session-preference | 28/30 | 15 |
| temporal-reasoning | 120/133 | 16 |
| knowledge-update | 71/78 | 16 |
| single-session-assistant | 55/56 | 21 |
| **Total** | **458/500** | **120** |

Reader time: mean 71.3 s, median 55.8 s, p95 180.3 s per case. Mean Titan tool calls per case: 7.6.

## Setup

- Reader: GLM 5.3, reasoning effort `high`, via OpenCode Go (OpenAI-compatible chat endpoint; `readers_openai.py`).
- Tools: case-bound Titan `search`, `scene`, `recent` only, served by `mcp_server.py`.
- Memory: frozen R5 Titan stores, one per case. The stores are deliberately not in this repo (hashes are in `preflight.json`).
- One original attempt per case, no semantic retries.
- Judge: GPT-6.2 Sol, high effort, frozen official LongMemEval rubric.
- Harness files: `prepare.py`, `readers_openai.py`, `mcp_server.py`, `settings.py`, `source_evidence.py`, `spend_gate.py`, `grade.py`, `recover_json_output.py`.

## Notes and caveats

- Mislabelled metadata: `summary.json` was produced by a grading script shared with the Claude runs. Its fields `claude_correct` / `claude_label` hold THIS reader's (GLM 5.3) results, and its `reader` block says `claude-opus-5-5`, which is wrong for this run. Every `delivery-provenance.json` records `requested_model: glm-5.3` with `reasoning_effort: high`. `r5_*` fields are the original R5 baseline (477/500), not this reader. `claude_generation_usage` is zeros because usage is not tracked there.
- `readers.log` shows 375 errors from the raw run (JSON wrapped in prose). 370 were format-recovered afterwards; the 5 left are malformed and count as zero (`reader_failures: 5` in `summary.json`).
- Of the 42 incorrect cases, 32 were format-recovered and 5 were malformed; the rest were parsed directly.
- The development set caveat applies: R5 was tuned on these 500 cases. Source-evidence audit of citations was not run.

## How to inspect a case

Each case is `run/case-NNN/`:

- `question.json`: the question and reference date.
- `answer.json`: the final graded answer (after any format recovery). `rawfinal.txt` is the reader's original final text.
- `tools.jsonl.gz`: the Titan tool trace, e.g. `gunzip -c run/case-000/tools.jsonl.gz | head`. Small logs (`events.jsonl`) stay plain, large ones are `.gz`.
- `delivery-provenance.json`: model, effort, turns, tool calls, tokens, seconds, `format_recovered` flag and any error.
- `prompt.txt`, `reader-prompt.txt`, `instructions-delivery.json`: what the reader was given (hashes).
- `tool-state.json`, `tools.stderr`, `dispatch-claim.json`, `provider-errors.jsonl` (some cases): tool counters and run bookkeeping.

## Folder guide

- `results.csv`: per-case label, errors, tool calls, seconds.
- `summary.json`: totals, per-category, timing (see metadata note above).
- `CASES.md`: table of all cases, incorrect ones first.
- `run/evaluation/`: rubric inputs, outputs, attempts, labels, ledger and freeze files.
- `run/frozen/SKILL.md`: the frozen Titan workflow skill given to the reader.
- `preflight.json`: code/skill/store hash manifest. `grade.log`, `readers.log`: run logs.
- Scripts: see Setup. Absolute paths were scrubbed to `<workspace>/`, `~`, `<user>`.
