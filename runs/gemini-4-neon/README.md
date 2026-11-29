# Gemini 4 Neon on Titan R5: LongMemEval-S

**480/500 correct (96.0%)** under the rubric score. Strict delivery is also 480/500 (96.0%): per `../../COMPARISON.md`, no answers needed format recovery and none were malformed. There were 0 reader failures and 0 judge failures.

Per-case verdicts, with the 20 incorrect cases listed first, are in [CASES.md](CASES.md).

| Category | n | Correct |
|---|--:|--:|
| knowledge-update | 78 | 78 |
| multi-session | 133 | 123 |
| single-session-assistant | 56 | 56 |
| single-session-preference | 30 | 29 |
| single-session-user | 70 | 66 |
| temporal-reasoning | 133 | 128 |
| **Total** | **500** | **480** |

The original R5 baseline (GPT-6.1 Sol answers, re-graded with this judge) scored 477/500 (`r5_label` column). It is a different reader, not this run.

## Setup
- **Reader:** Gemini 4 Neon, High thinking, called through the Gemini API (not a CLI wrapper).
- **Harness:** its own "neon-r5" harness (`readers.py`, `mcp_server.py`, `lanes.py`, `spend_gate.py`). The other readers used the shared harness, so this one is not strictly like-for-like.
- **Tools:** case-bound Titan `search`, `scene` and `recent`, with one original attempt per case.
- **Stores:** frozen R5 Titan memory stores, one per case. They are deliberately not in this repo.
- **Judge:** GPT-6.2 Sol at high effort, applying the frozen official LongMemEval rubric (`grade.py`).
- **Cost and speed (`summary.json`):** mean 144.6 s per case, median 103.3 s, p95 398.1 s. Mean 20.2 Titan tool calls per case.

## Caveats
- It finished 245 cases after the billing cap was removed. Google paused requests when the billing account hit its monthly cap. The first 255 cases completed before that.
- 2 interrupted cases resumed from their saved turns.
- Grading reused the 27 batches already graded before the cap.
- Reader times include spend-gate and rate-limit waits, so they are not pure model latency.
- R5 was tuned on these 500 cases, and this measures reader plus Titan together. GPT-6.2 Sol is the judge for all readers, including its own answers. No source audit was run.

## How to inspect a case
Each case is in `run/case-NNN/`:
- `answer.json` is the final answer that was graded (`rawfinal.txt` is the reader's raw final message).
- `question.json` is the question.
- `tools.jsonl.gz` is the Titan tool trace, and `events.jsonl.gz` is the event log.
- `neon-prompt.txt` and `prompt.txt` are the prompts the reader was given.
- `provider-errors.jsonl` and `transport-attempt-*.json` appear only in cases that hit provider errors.

```
cat run/case-000/answer.json
cat run/case-000/question.json
gunzip -c run/case-000/tools.jsonl.gz | head
```

Judge inputs, outputs and labels are in `run/evaluation/`. Reader instructions are in `run/frozen/SKILL.md`.

## Folder guide
- `results.csv` has one row per case (`neon_label`, `r5_label`, tool calls, reader seconds). `summary.json` has the aggregates. [CASES.md](CASES.md) is a readable view of both.
- **Final run:**
  - `prepare.py` verifies and copies the stores.
  - `readers.py`, `mcp_server.py`, `lanes.py` and `spend_gate.py` run the readers.
  - `finish_run.py` finishes the remaining cases.
  - `grade.py` grades the answers.
  - `verify.py` checks the results.
  - `source_evidence.py` handles source evidence.
  - `settings.py` holds the paths.
  - `grade-final.log` is the grading log.
- **Pilot, smoke and preflight (not results):**
  - `pilot.log` is a 4-case pilot (case-000 to case-003).
  - `preflight.log` and `preflight.json` record the store verification.
  - `sol-*smoke.*` and `judge-smoke/` are judge connectivity checks.
  - `sol-runtime-path*` are scratch pointers to a temporary judge runtime.
- **Partial run (superseded):** `partial/`, `partial.py` and `partial-grade.log` hold the 255-case interim result (240/255) from before the billing pause. `partial/RESULTS.md` says the run was still incomplete.
- **Lane tuning and resume logs:** `lane-tuning.json`, `reader-lanes.txt`, `readers-paced.log`, `readers-resume*.log`, `finish-*.log`. These show concurrency tuning (8, then 6, then 5 lanes, ending at 4) under 429 rate limits, and the resumed runs.

The final 500-case result is what `results.csv` and `summary.json` report (500 rows, 480 labelled `yes`, matching `summary.json`). The `partial/` files are a separate subset and are not the final score.

Back to [../../README.md](../../README.md).
