# GPT-6 Luna on LongMemEval-S: Titan R5 (three arms)

**Headline: full Titan scored 465/500 (93.0%)** with GPT-6 Luna (xhigh effort) as reader, judged by **GPT-6.1 Terra (high effort)**.

> **Judge note:** most other runs in this repo were judged by GPT-6.2 Sol. This run's scores are Terra judgments, so do not compare them directly with those rows. A partial Sol re-grade exists (see Caveats).

| Arm | Correct | Accuracy | Mean reader time | Mean Titan tool calls |
|---|---:|---:|---:|---:|
| full (full Titan) | 465/500 | 93.0% | 86.05 s | 10.83 |
| baseline (no Titan, full history) | 461/500 | 92.2% | 19.54 s | 0 |
| no_scene (Titan, scene opening off) | 446/500 | 89.2% | 92.21 s | 10.61 |

Per category (correct / total):

| Category | n | full | baseline | no_scene |
|---|---:|---:|---:|---:|
| knowledge-update | 78 | 77 | 73 | 75 |
| multi-session | 133 | 114 | 113 | 111 |
| single-session-assistant | 56 | 56 | 56 | 52 |
| single-session-preference | 30 | 26 | 24 | 23 |
| single-session-user | 70 | 70 | 69 | 67 |
| temporal-reasoning | 133 | 122 | 126 | 118 |
| **Total** | 500 | **465** | **461** | **446** |

Paired changes (`paired.json`): full vs baseline, 14 recoveries and 10 regressions (net +4). Full vs no_scene, 28 recoveries and 9 regressions (net +19). All 500 cases appear in every arm. Times are client wall time including startup; ingestion and grading are excluded.

## What the arms mean

- **full**: the reader uses Titan memory tools (search, scene opening, neighbor navigation) over the frozen R5 store, with the verbatim R5 workflow.
- **baseline**: no Titan. The reader gets the full original chat history in the prompt.
- **no_scene**: same prompt, workflow and store as full, but scene opening and neighbor navigation are disabled. Native source passages from search stay available.

What it shows, per `report.md`: scene access gained 19 net correct answers over no_scene, and full Titan gained 4 net answers over the full-history baseline. These are one-run observed differences, not a demonstrated general superiority claim. Note that temporal-reasoning is the one category where baseline (126) beat full (122).

## Setup

- Reader: `gpt-6-luna`, `model_reasoning_effort="xhigh"` (from `settings.py` and each case's `receipt.json`), fresh session per answer.
- Judge: `gpt-6.1-terra`, high effort, frozen official rubric, fresh session per grade.
- Memory: the frozen `titan-repair-round5` stores (which scored 477/500 in the original R5 run), cloned identically for both Titan arms. Titan tools are served through a thin MCP transport checked against the original CLI (`adapter-parity.json`, `adapter-checks/`).
- 459 code files and 500 stores were verified before dispatch (`PREFLIGHT.json`).

## Caveats

- **Different judge** from the leaderboard's main rows (Terra, not Sol); not the original LongMemEval GPT-4o judge either.
- **R5 was tuned on these cases.** This is not a new held-out evaluation.
- **Administrative zeros stay in the denominator:** baseline cases 197 and 370 (malformed JSON); no_scene cases 63 and 95 (invalid citation fields) and 318 (tools unavailable). Malformed JSON was not repaired.
- **Interruptions:** some attempts were interrupted and resumed; only unfinished jobs were rerun. A strict count that scores affected cases as zero (`attempt-sensitivity.json`) gives full 446, baseline 456, no_scene 423.
- **Partial Sol re-grade:** `sol_grade.py` / `sol-judges/` / `sol-*.log` hold an independent GPT-6.1 Sol (high) regrade that was only partly run. It has 128 completed receipts (baseline 45, full 41, no_scene 42, all in cases 0 to 251), all labelled "yes". Terra labelled 123 of those 128 "yes". The 5 disagreements are baseline 102 and 154, and no_scene 2, 102 and 152. It covers too little to give a Sol total, so no Sol score is claimed.
- **Excluded from the repo:** memory stores, Titan source, per-case `histories.json`, and `inputs/` (public LongMemEval histories). Absolute paths are scrubbed to `<workspace>/`, `~`, `<user>`, `<thread>`.
- Large logs (`*.jsonl`, `prompt.txt` over 8 KB) are gzip-compressed.

## How to inspect a case

```bash
cd runs/gpt-6-luna
gunzip -c arms/full/case-000/tools.jsonl.gz | head      # Titan tool calls
gunzip -c arms/baseline/case-000/prompt.txt.gz | head -c 2000
cat arms/full/case-000/answer.json
cat judges/full/case-000/rawfinal.txt                   # Terra verdict
```

All 500 cases with verdicts per arm are in [CASES.md](CASES.md), full-arm failures first.

## Folder guide

- `report.md`, `summary.json`, `results.csv`, `paired.json`: write-up and scores (`results.csv` has per-case time, tool calls, tokens).
- `arms/<arm>/case-NNN/`: per-case reader files: `prompt.txt`(`.gz`), `answer.json`, `rawfinal.txt`, `receipt.json`, `events.jsonl.gz`, `tools.jsonl.gz` (Titan arms), `question.json`.
- `judges/<arm>/case-NNN/`: Terra judge prompt, raw verdict and receipt. `sol-judges/`: partial Sol re-grade.
- `contract.json`, `PREFLIGHT.json`, `source-identity.json`, `source-code-manifest.json`, `adapter-parity.json`, `independent-source-review.json`: frozen setup and verification.
- `integrity-*.json`, `reader-completion.json`, `final-*`, `attempt-sensitivity.json`, `baseline-format-amendment.json`: audits and disclosures.
- `interrupted-attempts/`, `interruption-resume*`, `recovery-*.log`, `transport-recovery-*.json`: interruption and recovery records.
- `*.py` (`engine`, `settings`, `mcp_server`, `prepare`, `gate`, `verify`, `report`, `sol_grade`, ...): the harness scripts.
- `baseline-ingestion-*.json`, `preparation-*.json`, `worker-*.json`, `readers-*.log`, `judges-*.log`, `terra-resume-*.log`, `prepare-*.log`, `sol-*.log`: batch and worker logs.

Back to the main repo: [../../README.md](../../README.md)
