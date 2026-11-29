# Claude Haiku 5.5 on LongMemEval-S with Titan

**Rubric score: 455/500 (91.0%).** **Strict delivery: 455/500 (91.0%)**, as reported in [COMPARISON.md](../../COMPARISON.md) (strict counts any answer that needed format recovery as zero).

Verified from `results.csv`: 455 `yes` / 45 `no`, matching `summary.json` (`claude_correct: 455`) and COMPARISON.md.

| Category | Correct | n | % |
|---|---|---|---|
| single-session-user | 66 | 70 | 94.3 |
| multi-session | 113 | 133 | 85.0 |
| single-session-preference | 24 | 30 | 80.0 |
| temporal-reasoning | 125 | 133 | 94.0 |
| knowledge-update | 71 | 78 | 91.0 |
| single-session-assistant | 56 | 56 | 100.0 |

Original R5 baseline on the same cases: 477/500 (rubric gains 7, losses 29 vs R5).

## Setup

- **Reader:** Claude Haiku 5.5 (`claude-haiku-5-5`), effort `high`, headless `claude -p`. All 500 `delivery-provenance.json` files show `requested_model` and `models_seen` as `claude-haiku-5-5`.
- **Tools:** case-bound Titan MCP tools only: `search`, `scene`, `recent` (`mcp_server.py`).
- **Stores:** frozen R5 Titan memory stores (not included in this repo).
- **Judge:** GPT-6.2 Sol (high), frozen official LongMemEval rubric. Artifacts in `run/evaluation/`.
- **Usage:** mean 8.51 Titan tool calls per case; reader wall time mean 17.6 s, median 15.8 s, p95 30.2 s; CLI-reported API-equivalent cost $4.13 total.

## Delivery notes and caveats

- **Interrupted run:** the run hit the Claude 5-hour usage limit; 246 cases produced no answer and were re-run fresh after the reset (per COMPARISON.md). `readers.log` and `readers-resume.log` each contain 500 case entries.
- **One reader failure:** `case-172` (multi-session) returned a fenced JSON block with unescaped quotes in the answer text, which failed to parse (`JSONDecodeError`). It is scored incorrect (`infrastructure_failure: true` in its `answer.json`; `reader_failures: 1` in `summary.json`). `rawfinal.txt` holds the original text.
- **Strict vs rubric:** both are 455/500 per COMPARISON.md. This folder holds no per-case recovery flags I could find, so the strict figure is taken from COMPARISON.md rather than re-derived here.
- **Metadata label:** `summary.json` and `grade.py` label the reader as `claude-opus-5-5`. This looks like a copy-over from another run's template; the per-case provenance files show Haiku 5.5 was the model that actually ran.
- The `claude_label` column in `results.csv` is this reader; `r5_label` is the original R5 baseline.
- Source-evidence audit (strict evidentiary credit) was not run, per COMPARISON.md.
- Paths in logs were scrubbed (`<workspace>/`, `~`, `<user>`).

## How to inspect a case

Each case lives in `run/case-NNN/`:

- `answer.json`: final parsed answer (answer, citations, uncertainty)
- `rawfinal.txt`: the reader's raw final message
- `question.json`: question and reference date
- `tools.jsonl.gz`: Titan tool-call trace
- `events.jsonl.gz`: full Claude Code event stream
- `prompt.txt` / `claude-prompt.txt`: prompts given to the reader
- `delivery-provenance.json`: model, effort, turns, token usage

```sh
cat run/case-000/question.json
cat run/case-000/answer.json
gunzip -c run/case-000/tools.jsonl.gz | head
```

Per-case verdicts, with the incorrect cases listed first: [CASES.md](CASES.md).

## Files in this folder

| File | Purpose |
|---|---|
| `CASES.md` | Table of all 500 cases with verdicts, tool calls, seconds |
| `results.csv` | Per-case labels, tool calls, reader seconds, errors |
| `summary.json` | Aggregate scores, usage, timing |
| `readers.py` | Launches headless Claude readers per case |
| `mcp_server.py` | Case-bound Titan tool wrapper |
| `prepare.py`, `settings.py`, `source_evidence.py`, `spend_gate.py` | Case prep, paths, evidence helper, spend guard |
| `recover_json_output.py` | Post-run delivery normalization (format recovery, strict sensitivity) |
| `grade.py`, `grade.log` | Rubric grading driver and log |
| `readers.log`, `readers-resume.log` | Reader run logs (initial and resume) |
| `preflight.json` | Preflight check output |
| `run/evaluation/` | Rubric inputs, outputs, labels, ledger, freeze files |
| `run/frozen/SKILL.md` | Frozen skill file given to the reader |

Back to the main repo: [../../README.md](../../README.md)
