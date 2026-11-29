# Titan on LongMemEval-S: GPT-6.1 Terra reader

## Headline

| Metric | Score |
|---|---|
| Rubric (official LongMemEval rubric, GPT-6.2 Sol judge) | **448 / 500 (89.6%)** |
| Strict delivery (format-recovered answers counted as zero) | **448 / 500 (89.6%)** |
| Original R5 baseline, same judge (for reference) | 477 / 500 |

Strict equals rubric because no answer needed format recovery (COMPARISON.md lists 0 recovered, 0 malformed; every `rawfinal.txt` here is a bare JSON object). Source-evidence auditing was not run, so strict *evidentiary* credit is unchecked.

## By category

| Category | Correct | n | % |
|---|--:|--:|--:|
| knowledge-update | 74 | 78 | 94.9 |
| multi-session | 105 | 133 | 78.9 |
| single-session-assistant | 55 | 56 | 98.2 |
| single-session-preference | 28 | 30 | 93.3 |
| single-session-user | 67 | 70 | 95.7 |
| temporal-reasoning | 119 | 133 | 89.5 |
| **Total** | **448** | **500** | **89.6** |

Recomputed from `results.csv`; matches `summary.json` and the COMPARISON.md row and column.

## Setup

- **Reader:** GPT-6.1 Terra, high effort, run with headless `codex exec` (`requested_model: gpt-6.1-terra`, `effort: high` in all 500 `delivery-provenance.json`). Shell, patch, web, apps and multi-agent features were disabled.
- **Tools:** case-bound Titan MCP tools only: `search`, `scene`, `recent`.
- **Memory:** frozen R5 Titan stores, one per case. The stores are deliberately not in this repo.
- **Judge:** GPT-6.2 Sol (high), frozen official LongMemEval rubric (self-grading caveat: Sol also judged the R5 baseline family).
- **Speed and depth:** mean 21.3 s, median 20.2 s, p95 32.5 s per question; mean 5.99 Titan tool calls. About 60.1M input tokens and 242K output tokens in total.
- **Reliability:** 0 reader failures, 0 judge failures (500/500 accounted for in `readers.log`).

## Notes and caveats

- **Three null answers scored as administrative zeros.** case-064 (`0862e8bf_abs`), case-129 (`60bf93ed_abs`) and case-288 (`71017277`) returned `"answer": null` with an explanation in `uncertainty` (the model declined). They are flagged `administrative_zero` in `run/evaluation/rubric-labels.json` and scored incorrect. The two `_abs` ids are abstention-type questions, so these may have been scored differently under a lenient reading. They are counted as wrong in all numbers here.
- **Stale metadata in `summary.json`:** its `reader` block says `claude-opus-5-5`, and fields are named `claude_correct` / `claude_label`. These are inherited harness names; the per-case provenance files and `readers_codex.py` confirm this run's reader is GPT-6.1 Terra. `claude_correct` and `claude_label` hold this reader's results. `r5_*` is the original R5 baseline.
- `summary.json` `rubric_gains: 2` and `rubric_losses: 31` are relative to the R5 baseline (477), net 448.
- Development set: R5 was tuned on these 500 cases. Scores measure reader plus Titan together.
- Absolute paths in logs were scrubbed to `<workspace>/`, `~`, `<user>`. Logs over 8 KB are gzipped.

## How to inspect a case

Each case is in `run/case-NNN/`:

- `question.json`: the question and reference date.
- `answer.json`: the final structured answer (answer, citations, uncertainty). `rawfinal.txt` is the reader's raw final message.
- `tools.jsonl.gz`: the Titan tool trace. `events.jsonl.gz`: full `codex exec` event stream.
- `prompt.txt` / `reader-prompt.txt`: prompts given to the reader. `delivery-provenance.json`: model, effort, tool calls, tokens, wall time.

```
gunzip -c run/case-000/tools.jsonl.gz | head
cat run/case-000/answer.json
```

Grading artifacts are in `run/evaluation/` (`rubric-inputs/`, `rubric-outputs/`, `rubric-labels.json` with per-case labels, freeze and ledger files with hashes).

## Folder guide

| File | Purpose |
|---|---|
| `CASES.md` | Per-case table with incorrect cases listed first |
| `results.csv` | Per-case labels, tool calls, seconds |
| `summary.json` | Aggregate scores, usage, timing |
| `preflight.json` | Code, skill and store hashes checked before the run |
| `readers_codex.py` | Runs the `codex exec` readers |
| `mcp_server.py` | Case-bound Titan MCP wrapper (search, scene, recent) |
| `prepare.py`, `settings.py`, `spend_gate.py`, `source_evidence.py` | Harness setup, config, spend limit, evidence tooling |
| `recover_json_output.py` | Delivery normalization (recovers format issues; none needed here) |
| `grade.py` | Rubric grading and summary/results generation |
| `readers.log`, `grade.log` | Run logs |
| `run/` | Per-case folders and `evaluation/` |

Back to the [repo README](../../README.md).
