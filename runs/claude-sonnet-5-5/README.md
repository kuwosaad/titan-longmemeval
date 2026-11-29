# Claude Sonnet 5.5 on LongMemEval-S with Titan R5 memory

Reader: Claude Sonnet 5.5 (`claude-sonnet-5-5`, high effort, `claude -p`) answering 500 LongMemEval-S questions using only case-bound Titan tools.

## Headline

| Score | Result |
|---|---|
| Rubric (official LongMemEval rubric, GPT-6.2 Sol judge) | **468/500 (93.6%)** |
| Strict delivery (any format-recovered answer counts as zero) | **402/500 (80.4%)** |

Both numbers were recomputed from `results.csv` and the per-case `delivery-provenance.json` files and match `../../COMPARISON.md`. For reference, the original R5 baseline scored 477/500 on the same judge.

## Per-category (rubric)

| Category | Correct | n |
|---|--:|--:|
| knowledge-update | 72 | 78 |
| multi-session | 118 | 133 |
| single-session-assistant | 55 | 56 |
| single-session-preference | 28 | 30 |
| single-session-user | 69 | 70 |
| temporal-reasoning | 126 | 133 |
| **Total** | **468** | **500** |

Mean reader time is 13.2 s per question (median 11.7 s) and mean Titan tool calls are 5.87 per question (`results.csv`).

## Setup

- **Reader:** Claude Sonnet 5.5, effort `high`, run through the Claude Code CLI (`claude -p`). One original attempt per case, no semantic retries.
- **Tools:** the case-bound Titan MCP tools `search`, `scene`, `recent` (`mcp_server.py`). No other tools are intended.
- **Memory stores:** frozen R5 Titan stores, one per case. They are deliberately not included in this repo; `preflight.json` records their hashes and the 459-file code manifest hash.
- **Judge:** GPT-6.2 Sol (high), frozen official LongMemEval rubric, run by `grade.py`.

## Delivery notes and caveats

- **Usage-limit interruption:** the run hit the Claude subscription 5-hour usage limit. 157 cases produced no answer and were re-run fresh after the reset. Their failed first attempts are kept in `run/case-NNN/transport-attempt-1/` (157 folders; each `receipt.json` has the transport error). See `readers.log` and `readers-resume.log`.
- **Format recovery:** 78 cases have an `original_error` in `delivery-provenance.json`. 64 were recovered by parsing the single fenced JSON block (`format_recovered`). 14 were recovered from the saved trace after the reader called Claude Code's built-in `json_output` tool (`recovered_from_trace`, see `recover_json_output.py`). Strict delivery counts all 78 as zero, which gives 402.
- **Malformed (zero under both scores):** 7 cases (case-149, 175, 220, 399, 414, 418, 460). Malformed JSON was never repaired. They are marked `reader_error` in `results.csv`.
- **summary.json label mismatch:** the `reader` block in `summary.json` says `claude-opus-5-5`. This looks like a stale field copied from the Opus run. Every `delivery-provenance.json` here records `requested_model: claude-sonnet-5-5` and `models_seen: claude-sonnet-5-5`, and `readers.py` sets `MODEL = 'claude-sonnet-5-5'`. The summary's `claude_generation_usage.cost_usd` (42.19) is consistent with Sonnet's roughly $0.084 per question in COMPARISON.md. The `claude_label` column is this reader's label; `r5_label` is the original R5 baseline.
- **Caveats shared by all readers** (see `../../COMPARISON.md`): R5 was tuned on these 500 cases, the score covers reader plus Titan together, GPT-6.2 Sol graded its own family's answers, and no source audit of strict evidentiary credit was run.
- **Redaction:** absolute paths were scrubbed to `<workspace>/`, `~`, `<user>`.

## How to inspect a case

Per-case files are in `run/case-NNN/`:

- Final answer: `answer.json` (parsed). The raw reader output is `rawfinal.txt`.
- Question: `question.json` (question and reference date). The full prompt is `prompt.txt`.
- Tool trace: `tools.jsonl.gz` (Titan calls and results). The full CLI event stream is `events.jsonl.gz`.
- Delivery receipt: `delivery-provenance.json` (model, cost, seconds, recovery flags).

```
gunzip -c run/case-000/tools.jsonl.gz | head
cat run/case-000/answer.json
```

The grader's verdicts are in `run/evaluation/rubric-labels.json`. Per-case inputs and outputs are in `rubric-inputs/` and `rubric-outputs/` (batched), and every attempt is in `rubric-attempts/`. The full table of verdicts, tool calls and times is in [CASES.md](CASES.md), with incorrect cases listed first.

## Files in this folder

| File | Purpose |
|---|---|
| `CASES.md` | Table of all 500 cases (verdict, tool calls, seconds, delivery note) |
| `results.csv` | Per-case scores (`claude_label`, `r5_label`, errors, tool calls, seconds) |
| `summary.json` | Aggregate scores and usage (see the `reader` label caveat above) |
| `run/case-NNN/` | Per-case reader artifacts |
| `run/evaluation/` | Judge inputs, outputs, labels, ledger and freezes |
| `readers.py` | Launches `claude -p` readers per case, in parallel |
| `mcp_server.py` | Case-bound Titan MCP wrapper (`search`, `scene`, `recent`) |
| `recover_json_output.py` | Post-run delivery normalization (format and `json_output` recovery) |
| `grade.py` | Runs the judge and writes `results.csv` and `summary.json` |
| `prepare.py`, `settings.py` | Case preparation and paths |
| `source_evidence.py` | Read-only source audit MCP helper |
| `spend_gate.py` | Rate pacing helper (written for the Gemini harness; not relevant to this reader) |
| `preflight.json` | Store and code hashes captured before the run |
| `readers.log`, `readers-resume.log`, `grade.log` | Run logs |

Back to the [main README](../../README.md).
