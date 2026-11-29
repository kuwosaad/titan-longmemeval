# Titan LongMemEval-S: GPT-6.1 Sol, repair round 5 (R5)

## Headline

**477 / 500 correct (95.4%)** on the LongMemEval-S rubric, graded by **GPT-6 Astra (high effort)**.
A separate source-evidence audit credits **410 / 500 (82.0%)**: 409 supported successes plus one supported answer with a quotation error.
Per-case table: [CASES.md](CASES.md).

| Category | Correct | Source credit |
|---|---:|---:|
| single-session-user | 69 / 70 | 62 |
| single-session-assistant | 56 / 56 | 55 |
| single-session-preference | 29 / 30 | 29 |
| multi-session | 120 / 133 | 92 |
| temporal-reasoning | 126 / 133 | 104 |
| knowledge-update | 77 / 78 | 68 |
| **Total** | **477 / 500** | **410 / 500** |

Per-category figures were recomputed from `run/evaluation/rubric-labels.json` and `source-labels.json` and match `rubric-summary.json` and `summary.json`.

## Setup

- **Reader:** `gpt-6.1-sol`, reasoning effort `high`. One fresh attempt per question, with case-bound Titan tools (search, scene, recent) over that case's memory store. Confirmed from all 500 `usage/per-question.csv` rows and each case's `agent-config.json`.
- **Judge:** **GPT-6 Astra, high effort**, with the upstream LongMemEval rubric prompt. **This differs from the other runs in this repo, which were judged by GPT-6.2 Sol**, so scores are not strictly like-for-like.
- **Source audit:** a separate Astra/high pass, run after the rubric labels were frozen. It never changes the rubric labels.
- **Other models:** `gpt-6.1-terra/high` wrote the code change, `gpt-6.1-sol/high` reviewed failures, and `gpt-6-astra/medium` was the advisor (`summary.json`, `models`).
- **What R5 changed:** one small retrieval-brief repair (`app/retrieval_pipeline/brief.py`). Compact display could pick a six-item compiled-memory prefix that erased every reserved original-source passage. R5 keeps the leading fact, then fits the bounded source reservation before later facts use the existing budget. No new tool, field or default budget was added. Reader prompts and save prompts were unchanged from R4, and **no scenes were re-saved**. See [RESULTS.md](RESULTS.md).
- **Timing and tools** (derived from `usage/per-question.csv`, 500 rows): mean reader time 31.95 s, median 28.61 s. Mean Titan search/scene/recent calls 4.27 per question. Mean native tool calls 4.32.

## Why this run matters

This is the original R5 run. **Its frozen memory stores are the ones every other reader in this repo later used.** The stores are not included here. Reading the other runs against this one isolates the reader and judge, not the memory.

## Caveats

- **Different judge** (Astra/high here, GPT-6.2 Sol elsewhere). Do not compare rows as if the grader were fixed.
- **R5 was tuned on these 500 cases.** It is the result of five repair rounds that used these questions' failures, so 95.4% is not a held-out score. RESULTS.md says the remaining misses are not a universal ceiling.
- The target of more than 97.5% (488 correct) was **not** reached. R5 ties the earlier best R2 at 477.
- Source credit is much lower than the rubric score. In the source audit, 55 answers are only conditionally supported and 31 are source-underspecified, though the rubric accepted most of them. Rubric-correct does not mean fully source-verified.
- **Not included:** memory stores, Titan source code, per-case `histories.json`, and original absolute paths (scrubbed to `<workspace>/`, `~`). RESULTS.md links to a Sol mechanism review, an exact candidate review and a provider-403 investigation that sit outside this repo. They are not included.
- `run/evaluation/evaluation-contract.json` lists a reader of `gpt-6.1-terra` at `xhigh`. This conflicts with the per-case provenance and `summary.json` (Sol/high for all 500 readers). The contract looks like a stale template, and the per-case records are authoritative.
- Some readers logged transient Codex WebSocket 403 warnings and then completed. "Zero administrative failures" refers to usable deliveries.

## How to inspect a case

```sh
gunzip -c run/case-000/tools.jsonl.gz | head      # Titan tool calls and results
cat run/case-000/question.json run/case-000/answer.json
head run/case-000/prompt.txt                      # reader prompt (plain text)
```

Look up the grades in `run/evaluation/rubric-labels.json` (rubric) and `source-labels.json` (source audit, with a reason). The judge inputs are in `run/evaluation/rubric-inputs/` and `source-inputs/`, and the judge outputs are in `rubric-outputs/` and `source-outputs/`.

## Folder guide

| Path | Contents |
|---|---|
| [CASES.md](CASES.md) | 500-case table, incorrect cases first |
| [RESULTS.md](RESULTS.md) | Original R5 write-up (unedited; some of its relative links point outside this repo) |
| `summary.json`, `rubric-summary.json` | Totals, deltas vs R4 and R2, models |
| `run/case-NNN/` | Per case: question, answer, raw final, delivery provenance, `tools.jsonl.gz`, prompt |
| `run/evaluation/` | Rubric and source-audit labels, inputs, outputs, freezes, paired reports (`report*.md`) |
| `usage/` | `per-question.csv`/`.json` (tokens, timing, tool counts) and `summary.json`; see `usage/README.md` |
| `workers/` | Reader, judge and reviewer dispatch records; `sol-review/` (failure diagnoses), `astra-advisor/`, `protocol/` (integrity audits) |
| `implementation-vs-main.patch`, `implementation-vs-r4.patch` | The R5 code change (not applied to anything here) |
| `*-manifest.json`, `*-freeze.json`, `FINAL-INTEGRITY.json`, others | Hashes and integrity records |

Back to the [repo overview](../../README.md).
