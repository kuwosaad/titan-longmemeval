# Compact Titan reads on LongMemEval-S

Across 500 paired questions per reader, compact Titan responses reduced the text returned by search, scene, and recent-memory tools by **72% for Claude Opus 5.5** in the structured-delivery run and **81% for GPT-6.2 Sol**. Opus reader cost fell from **$78.00 to $42.20** across the 500 cases. The rubric scores moved from 486 to 489 for Opus and from 467 to 463 for Sol. The paired tests did not detect a difference in rubric accuracy. [Per-question results](compact-reads-cases.csv)

## Claude Opus 5.5

| Metric | R5 baseline | Compact reads | Compact reads with structured delivery |
|---|---:|---:|---:|
| Rubric score | 486/500 (97.2%) | 490/500 (98.0%) | 489/500 (97.8%) |
| Strict delivery score | 466/500 (93.2%) | 463/500 (92.6%) | 485/500 (97.0%) |
| Answers recovered from saved output | 21 | 30 | 4 |
| Unrecoverable deliveries | 0 | 1 | 0 |
| Titan characters per question | 29,812 | 9,049 | 8,453 |
| Input tokens per question | 49,595 | 31,712 | 29,627 |
| Reader wall seconds per question | 18.1 | 17.3 | 16.5 |
| Reader cost across 500 questions | $78.00 | $43.83 | $42.20 |

The compact-read run used the original text delivery mechanism. The structured-delivery run changed the final-answer instruction and used Claude Code's JSON schema. In that run, 496 deliveries passed the harness on the first pass. The other four called a nonexistent tool before delivering valid structured output. Those answers were recovered from saved output without making another model call. The strict score counts all recovered and unrecoverable deliveries as incorrect. [Opus R5 baseline](../runs/claude-opus-5-5/)

## GPT-6.2 Sol

| Metric | R5 baseline | Compact reads |
|---|---:|---:|
| Rubric and strict delivery score | 467/500 (93.4%) | 463/500 (92.6%) |
| Titan characters per question | 155,316 | 28,921 |
| Input tokens per question | 164,731 | 143,530 |
| Uncached input tokens per question | 25,075 | 15,203 |
| Reader wall seconds per question | 35.7 | 26.5 |

Sol requested the legacy `full` or `compact` detail options in 640 of 5,807 Titan calls in the follow-up. Both Sol runs had zero reader-reported errors and zero recoveries. The rubric scorer assigned an administrative zero to one baseline case with a null answer. That case accounts for one of the eight gains under the scoring rule. Codex reported token usage and elapsed time only. [Sol R5 baseline](../runs/gpt-6-2-sol/)

## Paired comparisons

Gains and losses count questions whose rubric label flipped. The p-values are from two-sided exact McNemar tests.

| Comparison | Gains | Losses | p |
|---|---:|---:|---:|
| Opus baseline → compact reads | 8 | 4 | 0.388 |
| Opus baseline → compact reads with structured delivery | 9 | 6 | 0.607 |
| Opus compact reads → compact reads with structured delivery | 3 | 4 | 1.000 |
| Sol baseline → compact reads | 8 | 12 | 0.503 |

These tests quantify the evidence for a change in rubric accuracy. Establishing equivalence would require a study designed for that purpose. Each configuration ran once, so the observed latency, token usage, and cost have no run-to-run estimate.

## Setup and measurements

All five runs used the same 500 frozen stores and questions. The reader model and high reasoning effort stayed fixed within each comparison. GPT-6.2 Sol at high effort graded all five runs with the same LongMemEval answer-check rubric, including the two Sol runs. The original Opus compact-read grading attempts had CLI failures. All 50 batches completed on retry and yielded a final rubric label for each case.

The case-bound benchmark adapter reused Titan's card and transcript renderers and session deduplication. It kept the benchmark's date filters and access to more detail. The reader prompt described those tool options while keeping the frozen Titan skill. The results measure the adapter and prompt together. Isolating the effect of the output format or production MCP caching would require separate runs. All three follow-up runs used the same Titan source snapshot. Its 465-file manifest has SHA-256 `b695196aa8008e1d912883e087309e4feb932c7dd6ef83b8a9db4398f736e1e1`.

Titan characters and call counts cover search, scene, and recent-memory responses. Per-question figures are arithmetic means across all 500 cases. Opus input totals include provider-reported cache reads and writes. Sol's input total already includes cached input. Reader cost and time cover answering only and exclude store preparation and grading. For one recovered Opus compact-read case, the CSV uses the original CLI result's token usage and cost because the normalized receipt omitted those fields.

The CSV contains five rows per case ID with the rubric outcome, delivery flags, and reader measurements. The case IDs match the public baseline runs. [Download the per-question CSV](compact-reads-cases.csv)
