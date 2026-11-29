# Eight readers on Titan R5 memories: LongMemEval-S (500 questions)

Every reader used the same frozen R5 Titan stores, code (459-file manifest), workflow skill, prompt and case-bound tools (`search`, `scene`, `recent`).
Each reader got one original attempt per case, with no semantic retries.
All answers were graded by the same judge: GPT-6.2 Sol at high effort, applying the frozen official LongMemEval rubric through `codex exec`.

"Strict delivery" counts any answer that needed format recovery as zero. Format recovery means parsing the single fenced JSON block when the reader wrapped it in prose.
Malformed JSON was never repaired and counts as zero under both scores.

| Reader | Rubric | Strict delivery |
|---|---:|---:|
| Claude Opus 5.5 | 486/500 (97.2%) | 466/500 (93.2%) |
| Gemini 4 Neon | 480/500 (96.0%) | 480/500 (96.0%) |
| Claude Sonnet 5.5 | 468/500 (93.6%) | 402/500 (80.4%) |
| GPT-6.2 Sol | 467/500 (93.4%) | 467/500 (93.4%) |
| DeepSeek V4.1 Flash | 459/500 (91.8%) | 454/500 (90.8%) |
| GLM 5.3 | 458/500 (91.6%) | 120/500 (24.0%) |
| Claude Haiku 5.5 | 455/500 (91.0%) | 455/500 (91.0%) |
| GPT-6.1 Terra | 448/500 (89.6%) | 448/500 (89.6%) |

| Type | n | Gemini 4 Neon | Claude Opus 5.5 | GPT-6.2 Sol | DeepSeek V4.1 Flash | GLM 5.3 | Claude Sonnet 5.5 | Claude Haiku 5.5 | GPT-6.1 Terra |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| knowledge-update | 78 | 78 | 76 | 76 | 72 | 71 | 72 | 71 | 74 |
| multi-session | 133 | 123 | 125 | 116 | 117 | 114 | 118 | 113 | 105 |
| single-session-assistant | 56 | 56 | 56 | 56 | 55 | 55 | 55 | 56 | 55 |
| single-session-preference | 30 | 29 | 30 | 29 | 26 | 28 | 28 | 24 | 28 |
| single-session-user | 70 | 66 | 70 | 67 | 66 | 70 | 69 | 66 | 67 |
| temporal-reasoning | 133 | 128 | 129 | 123 | 123 | 120 | 126 | 125 | 119 |

Claude vs Gemini 4 Neon: Claude-only correct 11, Gemini 4 Neon-only correct 5, McNemar p=0.2101
Claude vs GPT-6.2 Sol: Claude-only correct 24, GPT-6.2 Sol-only correct 5, McNemar p=0.0005
Claude vs DeepSeek V4.1 Flash: Claude-only correct 32, DeepSeek V4.1 Flash-only correct 5, McNemar p=0.0000
Claude vs GLM 5.3: Claude-only correct 32, GLM 5.3-only correct 4, McNemar p=0.0000
Claude vs Claude Sonnet 5.5: Claude-only correct 24, Claude Sonnet 5.5-only correct 6, McNemar p=0.0014
Claude vs Claude Haiku 5.5: Claude-only correct 34, Claude Haiku 5.5-only correct 3, McNemar p=0.0000
Claude vs GPT-6.1 Terra: Claude-only correct 41, GPT-6.1 Terra-only correct 3, McNemar p=0.0000

## Speed and search depth (per question)
| Reader | Mean time | Median time | Titan tool calls | Route |
|---|---:|---:|---:|---|
| Claude Opus 5.5 (high) | 18.1 s | 16.3 s | 5.0 | `claude -p` |
| GPT-6.2 Sol (high) | 35.7 s | 31.8 s | 12.0 | `codex exec` |
| DeepSeek V4.1 Flash (high) | 51.4 s | 40.5 s | 12.9 | OpenCode Go |
| GLM 5.3 (high) | 71.3 s | 55.8 s | 7.6 | OpenCode Go |
| Claude Sonnet 5.5 (high) | 13.2 s | n/a | 5.9 | `claude -p` |
| Claude Haiku 5.5 (high) | 17.6 s | n/a | 8.5 | `claude -p` |
| GPT-6.1 Terra (high) | 21.3 s | n/a | 6.0 | `codex exec` |
| Gemini 4 Neon (High thinking) | 144.6 s* | 103.3 s* | 20.2 | Gemini API (neon-r5 harness) |

*Neon times include spend-gate and rate-limit waits.

## Delivery
| Reader | Format-recovered answers | Malformed (zero) |
|---|---:|---:|
| Claude Opus 5.5 | 21 | 0 |
| GPT-6.2 Sol | 0 | 0 |
| DeepSeek V4.1 Flash | 5 | 4 |
| GLM 5.3 | 370 | 5 |
| Gemini 4 Neon | 0 | 0 |
| Claude Sonnet 5.5 | 78 | 7 |
| Claude Haiku 5.5 | 0 | 1 |
| GPT-6.1 Terra | 0 | 0 |

## Caveats
- **Development set:** R5 was tuned on these 500 cases.
- **System-level score:** these results measure the reader plus Titan memory together.
- **Self-grading:** GPT-6.2 Sol graded its own answers.
- **Source audit not run:** strict evidentiary credit has not been checked.
- **Gemini 4 Neon:** this run used neon's own harness. It finished 245 cases after the billing cap was removed, and the 2 interrupted cases resumed from their saved turns. Grading reused the 27 batches already graded before the cap.
- **R5 baseline:** the GPT-6.1 Sol row is R5's original answers, re-graded with the same judge.

- Sonnet and Haiku runs were interrupted by the Claude subscription 5-hour usage limit (157 and 246 cases); those cases produced no answer and were re-run fresh after the reset.
- Reader cost (Claude Code CLI-reported, API-equivalent): Opus $0.156, Sonnet $0.084, Haiku $0.0083 per question.
