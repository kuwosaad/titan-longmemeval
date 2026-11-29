# Titan Memory repair round 5 — final results

**GPT-6 Astra/high graded 477/500 answers correct (95.4%). The target was not reached.** This ties the previous best R2 score and improves on R4's 475/500. Exceeding 97.5% requires 488 correct answers. The separate source-evidence audit credits **410/500 (82.0%)**, unchanged from R4: 409 supported successes plus one supported answer with a quotation error.

| Run | Answer rubric | Source credit |
|---|---:|---:|
| Previous best R2 | 477/500 · 95.4% | 408/500 · 81.6% |
| R3 | 472/500 · 94.4% | 416/500 · 83.2% |
| R4 primary | 475/500 · 95.0% | 410/500 · 82.0% |
| R5 | **477/500 · 95.4%** | **410/500 · 82.0%** |

R5 needed no delivery-format recovery: primary and original strict single-frame totals are identical. For comparison, R4's original strict capture sensitivity is 474/500 rubric and 409/500 source; its primary includes the disclosed original-terminal recovery. All runs retain the full 500 denominator.

## What was fixed

Sol found a new, generic composition defect after R4. Retrieval reserved original-source passage slots, but compact display selected a six-item compiled-memory prefix that could erase every reserved passage and its pointer. Fictional examples reproduced this with actual product operations: a 20-record result containing five source passages became six compact records containing none.

The small repair preserves the leading compiled fact, then considers the existing bounded source reservation before later facts exhaust the brief's existing item/character budget. No new feature, tool, automatic scene read, ranking rule, response field, default budget or source-text transformation was added. The shared brief changes in **both full and compact** responses; the full memories array remains unchanged in matched fixtures. Source-only, fact-only, zero-budget and single-item controls retain their behavior.

Astra identified a long-passage counterexample in the first candidate: source-first ordering could consume the budget and hide the leading fact and a shorter passage. The revised simpler ordering fixes it. Later facts can still lose display space, and a source may not fit after the leading fact. This is a bounded allocation correction, not a guarantee of complete source coverage.

Actual R5 traces contain 873 mixed fact/source searches; 845 display a source in the brief. Seventeen of 20 compact calls display sources. Those are descriptive observations under fresh queries, not controlled cross-run improvement estimates. The [Sol mechanism review](../titan-repair-next-review/sol/mechanism-review.md) and [exact candidate review](../titan-repair-next-review/sol/candidate-review.md) document the deterministic evidence.

R4 reader instructions and save prompts were unchanged. **Zero scenes were re-saved, zero memories added and zero saving tokens used.** All 500 stores preserved the prior logical memory/source rows, and histories/questions were unchanged. No new causal extraction omission justified another save. The unrelated session/event-ID repair and shorter workflow candidate remain separate and were excluded from this treatment.

## What the answers show

Relative to R4, rubric cases 070, 288, 303 and 391 recovered; 232 and 267 regressed. Source credit gained nine cases and lost nine. Against R2, three rubric gains offset three losses. See the [paired report](run/evaluation/report.md) and [best-R2 comparison](run/evaluation/report-best-r2.md).

The score changes cannot all be credited to the repair. Case 303 genuinely opens the previously missed acquisition source, but none of its four searches exercises the changed mixed-evidence branch. Cases 070, 288 and 391 pass the rubric while the independent audit finds the requested source relation underspecified. Case 232 gives nearly the same conditional calculation that passed in R4. Case 267 contains conflicting user-stated start dates; the R5 reader correctly attributes both statements to the user, whereas R4 misattributed one to the assistant. Case 255 now opens the previously omitted museum sources, but unresolved chronology still prevents reference agreement.

Sol reviewed all 23 remaining misses and four gains, verifying 122 original events and 81 supplied citations against saved/opened evidence. There are **no further verified causal extraction omissions or replay targets**. Sol and Astra recommend no further pipeline-only full run without a new reproduced general defect. This is not a universal performance ceiling. See the [final Sol review](workers/sol-review/final-review.md), [case diagnoses](workers/sol-review/case-diagnoses.json) and [Astra advice](workers/astra-advisor/final-advice.md).

## Verification, grading and usage

The final source suite passed **968 tests and 202 subtests**, with three skips; the same three packaging files excluded in the previous experiment remain outside this source gate. All 42 applicable harness checks passed. Independent focused checks and fictional counterexamples passed. The integrated 459-file source matches the tested candidate; the [eight-file patch against public main](implementation-vs-main.patch) applies cleanly to a disposable export of `36a442bb8a1cf5204b2e41a16b9f05b20700ecab` and reproduces the frozen changed files. Public main remains unchanged; the experimental changes were not committed or pushed.

All 500 fresh Sol/high readers and 150 original Astra/high judges were collected. Each question received one rubric judgment and one separate source-audit judgment. Sol was the failure reviewer, not the answer grader. There were no answer-quality reruns, replacement judges, format recoveries or administrative zeros. One source judge underwent ordinary context compaction within its single original turn, retaining the same task, model, final and completion; this was not a rejudgment.

The [reader audit](workers/protocol/final-reader-integrity.md) and [evaluation audit](workers/protocol/final-evaluation-integrity.md) verify native identities, allowed same-case tools, frozen memberships/hashes, all 2,500 packet source-file hashes, ordered labels and paired totals. Packet checks mark all 992 supplied quotations as matching original, saved and opened evidence; the final integrity audit verified those flags and hashes rather than independently reopening every quotation. Recorded evidence cannot prove hidden provider behavior or semantic correctness.

Per query, R5 averaged **186,221 total tokens including cached input**, **4.274 Titan search/scene/recent actions**, **4.322 native tool calls**, and **31.95 seconds per reader attempt**. All 500 rows include telemetry and final grades. Input includes cached tokens; output includes reasoning. Duration is the complete attempt, not time to first correct evidence. Cache, concurrency and provider conditions varied, so no causal speed or billing claim follows. [Per-question CSV](usage/per-question.csv) · [Definitions](usage/README.md).

Some original readers encountered transient Codex WebSocket 403 warnings and subsequently completed. Zero administrative failures describes usable final deliveries, not an absence of transport errors. The separate [connection investigation](../provider-403-investigation/RESULTS.md) traces two screenshot warnings to different descendant readers surfaced in the parent timeline; it does not establish the server-side reason for the 403s.
