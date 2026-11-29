# Claude Opus 5.5 + Titan on LongMemEval-S

Back to the repo overview: [../../README.md](../../README.md)

## Headline

| Metric | Score |
|---|---:|
| Rubric score (GPT-6.2 Sol judge) | **486/500 (97.2%)** |
| Strict delivery (21 recovered-format cases counted as 0) | 466/500 (93.2%) |

Totals recomputed from `results.csv` match `summary.json`, `RESULTS.md` and `../../COMPARISON.md`. The 14 incorrect cases are listed first in [CASES.md](CASES.md).

## By category

| Category | n | Correct |
|---|---:|---:|
| knowledge-update | 78 | 76 |
| multi-session | 133 | 125 |
| single-session-assistant | 56 | 56 |
| single-session-preference | 30 | 30 |
| single-session-user | 70 | 70 |
| temporal-reasoning | 133 | 129 |

## Setup

- **Reader:** Claude Opus 5.5 (`claude-opus-5-5`), high effort, headless `claude -p`.
- **Tools:** only the case-bound Titan `search`, `scene` and `recent` (served by `mcp_server.py`). The prompt included the frozen R5 skill.
- **Memory stores:** frozen R5 stores, one per case (500, hash-verified in `preflight.json`). The stores are deliberately not in this repo.
- **Judge:** GPT-6.2 Sol (high) with the frozen official LongMemEval rubric, 50 batches of 10 (`grade.py`, `run/evaluation/`).
- **Speed and cost:** mean 18.1 s per question (median 16.3 s, p95 31.3 s); mean 5.03 Titan tool calls; about $78 API-equivalent in total (`summary.json`).

## Delivery notes and caveats

- Reader failures: 0. Judge failures: 0 (`results.csv` error columns are empty for all 500 rows).
- 19 finals had prose before one fenced JSON block; that block was parsed (`format_recovered` in `delivery-provenance.json`). Two cases (013, 459) used an output tool (`json_output`, or a non-existent `json` tool) before the final answer; the saved final answer was used (`recovered_from_trace`). Post-run script: `recover_json_output.py`, no model calls.
- Strict delivery counts all 21 as 0. Of the 21, 20 were judged correct (case-092 was already incorrect), so 486 - 20 = 466.
- Development-set result: R5 was tuned on these 500 cases. It measures reader plus memory together, not isolated retrieval.
- The source audit (strict evidentiary credit) has not been run.
- The R5 reader prompt was rewritten for function tools.
- `r5_label` in `results.csv` is the original R5 baseline (477/500, published judge), not this reader. `summary.json` reports the by-category R5 counts for that baseline. `RESULTS.md` also gives a same-judge re-judge of the R5 answers (469/500), so R5 per-category numbers differ between the two files.

## How to inspect a case

Each case is in `run/case-NNN/`:

- `answer.json`: the final answer (with citations and uncertainty).
- `question.json`: the question and reference date.
- `rawfinal.txt`: the reader's raw final text before parsing.
- `tools.jsonl.gz`: the Titan tool trace. `gunzip -c run/case-000/tools.jsonl.gz | head`
- `events.jsonl.gz`: full event stream. `gunzip -c run/case-000/events.jsonl.gz | head`
- `prompt.txt`, `claude-prompt.txt`, `mcp-config.json`, `instructions-delivery.json`: what the reader was given.
- `delivery-provenance.json`: turns, tool calls, usage, cost, wall time, recovery flags.
- `dispatch-claim.json`, `tool-state.json`, `stderr.txt`: run bookkeeping.

(Use `gunzip -c`; macOS `zcat` expects `.Z` files.)

## Files in this folder

| File | Purpose |
|---|---|
| `CASES.md` | Per-case table (incorrect cases first) |
| `results.csv` | Per-case labels, tool calls, reader seconds |
| `summary.json` | Totals, per-category counts, usage, timing |
| `RESULTS.md` | Original results write-up |
| `preflight.json` | Hashes of code, skill, wrapper and stores |
| `prepare.py`, `settings.py` | Setup and configuration |
| `readers.py`, `mcp_server.py` | Reader runner and Titan MCP tool server |
| `recover_json_output.py` | Post-run delivery normalization |
| `grade.py`, `grade.log` | Rubric grading and its log |
| `rejudge_r5.py`, `r5-rejudge/` | Re-judging of the original R5 answers |
| `source_evidence.py`, `spend_gate.py` | Source-evidence helper and spend limiter |
| `readers.log` | Reader run log |
| `run/case-NNN/` | Per-case artifacts |
| `run/evaluation/` | Rubric inputs, outputs, labels, ledger, attempts |
