# Titan on LongMemEval-S: GPT-6.2 Astra reader

**468 / 500 correct (93.6%) under the frozen official LongMemEval rubric.**
Strict-delivery score: **468 / 500**. No case needed format recovery, and none had malformed output (see delivery notes).

## Score by category

| Category | Correct | Total |
|---|---|---|
| single-session-user | 68 | 70 |
| multi-session | 115 | 133 |
| single-session-preference | 30 | 30 |
| temporal-reasoning | 125 | 133 |
| knowledge-update | 74 | 78 |
| single-session-assistant | 56 | 56 |
| **Total** | **468** | **500** |

Computed from `results.csv` and matching `summary.json`. Reader time per case: mean 25.03 s, median 22.32 s (p95 42.54 s). Titan tool calls per case: mean 5.45, median 4.

## Setup

- **Reader:** `gpt-6.2-astra`, reasoning effort `high`, run headless through `codex exec` (`readers_codex.py`, `MODEL` / `EFFORT`; also recorded in every `dispatch-claim.json` and `delivery-provenance.json`).
- **Tools:** only the case-bound Titan MCP tools `search`, `scene` and `recent` (`mcp_server.py`). Shell, patch, web, apps and multi-agent features are disabled. One attempt per case.
- **Memory stores:** frozen Round 5 (R5) Titan stores, one per case. They are deliberately not in this repo (`preflight.json` holds their hashes).
- **Judge:** GPT-6.2 Sol, high effort, frozen official LongMemEval rubric. Output is in `run/evaluation/`.

## Delivery notes and caveats

- All 500 `delivery-provenance.json` receipts have `error: null`, `retryable: false` and no `format_recovered` or `original_error` field. All 500 `rawfinal.txt` files parse as JSON, and all 500 `answer.json` files have the same four keys. So no case needed `recover_json_output.py` (a shared harness script) and none is zeroed for delivery. Strict equals rubric.
- `readers.log` ends with "Accounted for 500 cases: 0 errors, 0 retryable transport failures". `summary.json` reports `reader_failures: 0` and `rubric_judge_failures: 0`.
- **Metadata mislabel:** `summary.json` and `grade.py` were reused from a Claude-reader run. `summary.json` lists `"reader": {"model": "claude-opus-5-5"}`, and `grade.py` hard-codes that string. The reader that actually ran is `gpt-6.2-astra` at high effort, per `readers_codex.py`, `prepare.py` and the per-case receipts. The `readers_codex.py` docstring also says "GPT-6.2 Sol readers", but its `MODEL` constant is `gpt-6.2-astra`.
- **Column names:** in `results.csv` and `summary.json`, `claude_label` and `claude_correct` hold this run's scores. `r5_label` and `r5_correct` (477/500) are the original R5 baseline, not this reader. `summary.json` also shows 7 gains and 16 losses against that baseline.
- `tool_failure_status` in the answers is free text written by the reader. Three cases mention a transient syntax or parsing error that succeeded on retry.
- `usage` in the receipts reports `reasoning_output_tokens: 0` (case-000 as an example). `cost_usd` in `summary.json` is 0, so no cost figure is available.
- Paths were scrubbed to `<workspace>/`, `~` and `<user>`. Logs over 8 KB are gzipped.

## How to inspect a case

Per-case files are in `run/case-NNN/`:

- `question.json`: the question.
- `answer.json`: the final answer (answer, citations, uncertainty, tool_failure_status). `rawfinal.txt` is the unparsed text the reader returned.
- `tools.jsonl.gz`: the Titan tool trace. `events.jsonl.gz`: the full `codex exec` event stream. `tool-state.json` holds per-tool call counts.
- `prompt.txt` / `reader-prompt.txt`: the prompt given to the reader.
- `delivery-provenance.json`: model, effort, tool calls, token usage and wall seconds.

```
gunzip -c run/case-000/tools.jsonl.gz | head
cat run/case-000/question.json run/case-000/answer.json
```

The grade for each case is in `results.csv` and `run/evaluation/rubric-labels.json`. [CASES.md](CASES.md) lists every case, with the incorrect ones first.

## Files in this folder

| File | Purpose |
|---|---|
| `results.csv`, `summary.json` | Per-case and aggregate scores, tool calls and seconds |
| `CASES.md` | Case table with links, verdicts, tool calls and seconds |
| `readers_codex.py` | Runs the reader through `codex exec` |
| `mcp_server.py` | Case-bound Titan MCP wrapper (search, scene, recent) |
| `settings.py`, `prepare.py`, `preflight.json` | Paths, case preparation, store and code hashes |
| `spend_gate.py`, `source_evidence.py` | Harness helpers |
| `recover_json_output.py` | Post-run delivery normalization (it recovered nothing in this run) |
| `grade.py`, `grade.log` | Rubric grading with the Sol judge |
| `readers.log` | Reader run log |
| `run/case-NNN/` | Per-case artifacts |
| `run/evaluation/` | Judge inputs, outputs, labels, ledger and freeze records |

Back to the [main README](../../README.md).
