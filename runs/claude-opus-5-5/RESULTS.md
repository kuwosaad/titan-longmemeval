# Claude Opus 5.5 with Titan on LongMemEval-S (R5 harness)

- **Reader:** Claude Opus 5.5 at high effort, run as headless `claude -p`. Each reader had only the case-bound Titan `search`, `scene` and `recent` tools, and the prompt included the full frozen R5 skill.
- **Memories and code:** the frozen R5 stores (500 hash-verified copies) and the R5 code (459-file manifest).
- **Judge:** GPT-6.2 Sol at high effort, run through `codex exec`, applying the frozen official LongMemEval rubric (50 batches of 10).

## Scores
| Reader | Judge | Correct |
|---|---|---:|
| Claude Opus 5.5 | GPT-6.2 Sol | **486/500 (97.2%)** |
| Claude Opus 5.5, strict delivery (21 recovered-format cases = 0) | GPT-6.2 Sol | 466/500 (93.2%) |
| GPT-6.1 Sol, R5 original answers | GPT-6.2 Sol (re-judged) | 469/500 (93.8%) |
| GPT-6.1 Sol, R5 original answers | GPT-6 Astra (published) | 477/500 (95.4%) |

Same-judge paired comparison: Claude wins 21 cases and loses 4. Exact McNemar p = 0.0009.

## By question type (same judge)
| Type | n | Claude | R5 Sol |
|---|---:|---:|---:|
| knowledge-update | 78 | 76 | 76 |
| multi-session | 133 | 125 | 115 |
| single-session-assistant | 56 | 56 | 56 |
| single-session-preference | 30 | 30 | 29 |
| single-session-user | 70 | 70 | 69 |
| temporal-reasoning | 133 | 129 | 124 |

## Delivery normalization
These rules were applied uniformly after the run and made no model calls.
- 19 finals had prose before one fenced JSON block. That block was parsed.
- In 2 cases the reader first passed the answer to an output tool: Claude Code's built-in `json_output` (case 013), and a non-existent `json` tool that returned "No such tool" (case 459). The saved final answer was used.
- There were no transport failures, no reruns, and no semantic retries.

## Run cost and speed
- About $78 API-equivalent.
- 18.1 s mean per question (16.3 s median, 31.3 s p95).
- 5.0 Titan tool calls per question on average.

## Limits
- This is a development-set result: R5 was tuned on these 500 cases.
- It measures the reader plus memory system together, not isolated retrieval.
- The source audit (strict evidentiary credit) has not been run.
- The R5 reader prompt was rewritten for function tools in the same way neon-r5 rewrote it.

[Per-case results](results.csv) · [Summary](summary.json) · [R5 re-judge labels](r5-rejudge/labels.json)
