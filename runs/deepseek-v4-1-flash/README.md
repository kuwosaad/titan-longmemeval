# Titan on LongMemEval-S: DeepSeek V4.1 Flash reader

**Rubric score: 459/500 (91.8%).** Strict delivery score: **454/500 (90.8%)**, which counts the 5 format-recovered answers as zero. 4 further answers were malformed and are scored zero in both.

| Category | Correct | n |
|---|--:|--:|
| knowledge-update | 72 | 78 |
| multi-session | 117 | 133 |
| single-session-assistant | 55 | 56 |
| single-session-preference | 26 | 30 |
| single-session-user | 66 | 70 |
| temporal-reasoning | 123 | 133 |
| **Total** | **459** | **500** |

Computed from `results.csv`; it matches `summary.json` and `../../COMPARISON.md`. Per-case list: [CASES.md](CASES.md), with the incorrect cases first.

## Setup
- **Reader:** DeepSeek V4.1 Flash (`deepseek-v4.1-flash`), reasoning effort high, through OpenCode Go (OpenAI-compatible API, `readers_openai.py`).
- **Tools:** only the case-bound Titan tools `search`, `scene` and `recent`, served over MCP by `mcp_server.py`. One attempt per case.
- **Stores:** frozen R5 Titan memory stores, one per case. They are not in this repo. `preflight.json` holds their SHA-256 hashes.
- **Judge:** GPT-6.2 Sol (high) with the frozen official LongMemEval rubric. The judge is the same model family as one of the compared readers (see COMPARISON.md caveats).
- **Speed:** mean 51.4 s, median 40.5 s per question, 12.9 Titan tool calls on average.

## Delivery notes and caveats
- **Malformed finals (4), scored zero:** case-024, case-160, case-207 and case-494. The reader's final answer was not valid JSON (`JSONDecodeError`). They are marked incorrect in `results.csv` (`reader_error` column) and counted as `administrative_zero` in `summary.json`.
- **Format-recovered (5):** case-240, case-253, case-324, case-434 and case-476. The final was prose around one fenced JSON block, and `recover_json_output.py` parsed that block. They have `format_recovered: true` in `delivery-provenance.json`. Strict delivery = 459 - 5 = 454.
- **Labels in the data files come from a shared template.** The `results.csv` verdict column is named `claude_label`, and `summary.json` keys are `claude_correct` and similar. They hold this reader's scores. `r5_label` and `r5_correct` are the original R5 baseline (477/500). `summary.json` also lists `reader.model` as `claude-opus-5-5` and zero token usage. Those fields are stale template values. The per-case `delivery-provenance.json` records `deepseek-v4.1-flash` with `reasoning_effort: high`.
- **Versus R5:** 7 cases gained, 25 lost.
- **Dev set:** R5 was tuned on these 500 cases. The score measures the reader plus Titan together. No source audit was run, so strict evidentiary credit is unchecked.
- `spend_gate.py` is a Gemini rate-limit helper from a shared harness, and this run did not use it.

## How to inspect a case
Each case is `run/case-NNN/`.
- **Final answer:** `answer.json` (parsed: answer, citations, uncertainty). The raw model output is `rawfinal.txt`.
- **Question:** `question.json`. The full prompt is `prompt.txt` and `reader-prompt.txt`.
- **Tool trace:** `tools.jsonl.gz`, a log of every Titan call and its output.
  ```
  gunzip -c run/case-000/tools.jsonl.gz | head
  ```
- **Other files:** `events.jsonl` or `events.jsonl.gz` (model event stream), `delivery-provenance.json` (model, turns, usage, errors, recovery flags), `tools.stderr`, `tool-state.json`, `dispatch-claim.json`, `instructions-delivery.json`.
- **Grading:** `run/evaluation/` has rubric inputs, outputs, labels and a ledger. `run/evaluation/rubric-labels.json` holds the final labels.

## Files in this folder
| File | Purpose |
|---|---|
| `results.csv` | Per-case label, R5 label, reader error, tool calls, reader seconds |
| `summary.json` | Totals, per-category counts, timing, reader and judge settings |
| `CASES.md` | Case index with links |
| `preflight.json` | Frozen-store and code hashes |
| `readers_openai.py` | Reader driver for OpenCode Go |
| `mcp_server.py` | Case-bound Titan MCP server |
| `recover_json_output.py` | Post-run recovery of fenced-JSON finals |
| `prepare.py` | Copies and verifies frozen stores |
| `grade.py`, `grade.log` | Rubric grading driver and log |
| `readers.log` | Per-case reader log |
| `settings.py` | Path settings |
| `source_evidence.py` | Source-audit tool, not used in this score |
| `spend_gate.py` | Gemini spend pacing, unused here |
| `run/` | Per-case artifacts, `run/evaluation/`, and `run/frozen/` (SKILL.md) |

Back to the [main README](../../README.md).
