# Titan on LongMemEval-S: eleven readers, one memory

Full, inspectable runs of **eleven models** answering all **500 LongMemEval-S questions** using **Titan** as their only memory.
Every reader answered from the same frozen Titan R5 memory stores using the same three case-bound tools (`search`, `scene`, `recent`); the nine GPT-6.2 Sol-judged runs also share identical code, prompt and workflow skill. Answers were graded with the frozen official LongMemEval rubric. Nine runs share one judge (GPT-6.2 Sol, high); two earlier runs used a different judge and are marked †.

Click any model to see its README, its per-question index (`CASES.md`), and the raw trace for every one of its 500 questions.

## Leaderboard

| # | Reader | Rubric | Strict delivery | Mean time / q | Titan tool calls / q | Judge | Run |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | Claude Opus 5.5 | **486/500 (97.2%)** | 466/500 (93.2%) | 18.1 s | 5.0 | GPT-6.2 Sol | [runs/claude-opus-5-5](runs/claude-opus-5-5/) |
| 2 | Gemini 4 Neon | **480/500 (96.0%)** | 480/500 (96.0%) | 144.6 s\* | 20.2 | GPT-6.2 Sol | [runs/gemini-4-neon](runs/gemini-4-neon/) |
| — | GPT-6.1 Sol † | **477/500 (95.4%)** | 477/500 (95.4%) | 32.0 s | 4.3 | GPT-6 Astra | [runs/gpt-6-1-sol-r5](runs/gpt-6-1-sol-r5/) |
| 3 | Claude Sonnet 5.5 | **468/500 (93.6%)** | 402/500 (80.4%) | 13.2 s | 5.9 | GPT-6.2 Sol | [runs/claude-sonnet-5-5](runs/claude-sonnet-5-5/) |
| 3 | GPT-6.2 Astra | **468/500 (93.6%)** | 468/500 (93.6%) | 25.0 s | 5.4 | GPT-6.2 Sol | [runs/gpt-6-2-astra](runs/gpt-6-2-astra/) |
| 5 | GPT-6.2 Sol | **467/500 (93.4%)** | 467/500 (93.4%) | 35.7 s | 12.0 | GPT-6.2 Sol | [runs/gpt-6-2-sol](runs/gpt-6-2-sol/) |
| — | GPT-6 Luna (xhigh) † | **465/500 (93.0%)** | — | 86.1 s | 10.8 | GPT-6.1 Terra | [runs/gpt-6-luna](runs/gpt-6-luna/) |
| 6 | DeepSeek V4.1 Flash | **459/500 (91.8%)** | 454/500 (90.8%) | 51.4 s | 12.9 | GPT-6.2 Sol | [runs/deepseek-v4-1-flash](runs/deepseek-v4-1-flash/) |
| 7 | GLM 5.3 | **458/500 (91.6%)** | 120/500 (24.0%) | 71.3 s | 7.6 | GPT-6.2 Sol | [runs/glm-5-3](runs/glm-5-3/) |
| 8 | Claude Haiku 5.5 | **455/500 (91.0%)** | 455/500 (91.0%) | 17.6 s | 8.5 | GPT-6.2 Sol | [runs/claude-haiku-5-5](runs/claude-haiku-5-5/) |
| 9 | GPT-6.1 Terra | **448/500 (89.6%)** | 448/500 (89.6%) | 21.3 s | 6.0 | GPT-6.2 Sol | [runs/gpt-6-1-terra](runs/gpt-6-1-terra/) |

\*Neon times include spend-gate and rate-limit waits.

† **Different judge, so not ranked against the others.** GPT-6.1 Sol is the original Titan R5 run: it is the run that produced the frozen memory stores every other reader here used, graded by GPT-6 Astra (separate source-evidence audit: 410/500). GPT-6 Luna was graded by GPT-6.1 Terra; its strict figure is not comparable (see its README).

**Rubric** is the official LongMemEval judgment. **Strict delivery** additionally scores as zero any answer that needed format recovery (the reader wrapped its single fenced JSON answer in prose, so it was parsed out). Malformed JSON was never repaired and is zero under both. GLM 5.3's large gap is almost entirely format recovery: its answers were usually right but wrapped in prose.

Every number above was re-derived from each run's `results.csv` and per-case `delivery-provenance.json`.

## By question type

| Type | n | Opus 5.5 | Neon | Sonnet 5.5 | Astra | Sol | DeepSeek | GLM | Haiku 5.5 | Terra | 6.1 Sol † | Luna † |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| knowledge-update | 78 | 76 | 78 | 72 | 74 | 76 | 72 | 71 | 71 | 74 | 77 | 77 |
| multi-session | 133 | 125 | 123 | 118 | 115 | 116 | 117 | 114 | 113 | 105 | 120 | 114 |
| single-session-assistant | 56 | 56 | 56 | 55 | 56 | 56 | 55 | 55 | 56 | 55 | 56 | 56 |
| single-session-preference | 30 | 30 | 29 | 28 | 30 | 29 | 26 | 28 | 24 | 28 | 29 | 26 |
| single-session-user | 70 | 70 | 66 | 69 | 68 | 67 | 66 | 70 | 66 | 67 | 69 | 70 |
| temporal-reasoning | 133 | 129 | 128 | 126 | 125 | 123 | 123 | 120 | 125 | 119 | 126 | 122 |

## Does Titan help? (GPT-6 Luna ablation)

Same reader (GPT-6 Luna, xhigh), same judge (GPT-6.1 Terra), same 500 questions:

| Condition | Correct |
|---|---:|
| Full Titan | 465/500 (93.0%) |
| No Titan: entire chat history in the prompt | 461/500 (92.2%) |
| Titan with scene (original-conversation) opening disabled | 446/500 (89.2%) |

Opening original scenes was worth +19 net answers (28 recoveries, 9 regressions). Full Titan beat stuffing the full history into context by +4 net (14 recoveries, 10 regressions) while reading only retrieved memory. These are single-run differences, not general claims. All three arms are in [runs/gpt-6-luna](runs/gpt-6-luna/).

More detail, including McNemar tests against Opus 5.5 and delivery statistics, is in [COMPARISON.md](COMPARISON.md).

## What's in each run folder

```
runs/<model>/
├── README.md          setup, scores, caveats for this run
├── CASES.md           all 500 questions: verdict, category, tool calls, time, link
├── results.csv        per-case labels (reader verdict + R5 baseline)
├── summary.json       aggregate scores
├── readers*.py, grade.py, prepare.py, mcp_server.py, ...   the harness used
└── run/
    ├── case-000/ … case-499/
    │   ├── question.json            the question
    │   ├── answer.json              the reader's final answer (with citations)
    │   ├── rawfinal.txt             the reader's raw final output
    │   ├── delivery-provenance.json model, effort, format-recovery flags
    │   ├── tools.jsonl(.gz)         every Titan tool call and its result
    │   └── events.jsonl(.gz)        the reader's event trace
    ├── evaluation/      judge inputs, outputs, labels, ledger
    └── frozen/SKILL.md  the frozen workflow skill given to every reader
```

Large traces are gzip-compressed. Read one with:

```sh
gunzip -c runs/claude-opus-5-5/run/case-000/tools.jsonl.gz | head
```

## Caveats

- **Development set.** Titan R5 was tuned on these same 500 cases.
- **System-level score.** These results measure reader + Titan memory together, not the reader alone.
- **Self-grading.** GPT-6.2 Sol is the judge and also one of the readers.
- **Source audit not run.** Strict evidentiary credit (whether citations truly support the answer) has not been checked.
- **Gemini 4 Neon** ran on its own harness (same stores, tools, and judge), was paused by a billing cap partway through and resumed; see its README.
- **Interrupted runs.** Sonnet 5.5 and Haiku 5.5 hit a subscription usage limit; the affected cases (157 and 246) produced no answer and were re-run fresh.
- **Stale metadata.** In several runs `summary.json`'s `reader` block and the `claude_*` column names were inherited from the Opus template. The per-case `delivery-provenance.json` files record the model that actually ran; each run README notes this.
- **Not included.** The frozen Titan memory stores (one ~4 MB SQLite copy per case per run, ~18 GB total) are not in this repo. Absolute local paths in logs were replaced with `<workspace>`, `~`, or `<thread>`. The LongMemEval chat histories (`histories.json`, the public dataset) are also omitted; get them from the official LongMemEval release.
