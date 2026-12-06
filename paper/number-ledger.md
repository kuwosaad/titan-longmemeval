# Number ledger: *Memories Are Pointers, Not Truth*

This file traces every number in the paper *Memories Are Pointers, Not Truth: Source-Linked, Cross-Model Agent Memory with Titan* (Mohammad Saad, December 2026) to where it comes from.

## How to use it

1. Find the number in the paper, then find its row here. The **Where in paper** column gives the section, table or figure. Rows are grouped in paper order.
2. Open the source. Paths in backticks are files in this repository (`kuwosaad/titan-longmemeval`). Per-question results for each reader are in `runs/<reader>/results.csv`, and run summaries are in each run's `README.md` and `summary.json`.
3. Check the value. Page numbers are 1-based PDF page indices. Where a system card prints a different page label, that label is in brackets, so `p.17 [16]` means PDF page 17, printed page 16.
4. **Derived** rows show the arithmetic from sourced inputs, so you can recompute them.

Numbers that could not be traced to a source were removed from the paper before publication.

## Sources

| Short name | Source |
|---|---|
| Multi-Model Card | Titan Multi-Model System Card (2 December 2026), in this repo as `docs/titan-system-card.pdf`. PDF pages 8–41 carry printed labels 07–40 |
| System Card v7.8 | Titan System Card v7.8 (26 November 2026): earlier single-reader GPT-6.1 Sol/high evaluation with source audit and cache accounting |
| System Card v8.0 | Titan System Card v8.0 (26 November 2026): adds the GPT-6.2 Sol reader |
| Opus 5.5 Card | Titan x Claude Opus 5.5 System Card (29 November 2026) |
| Neon Card | Titan x Gemini 4 Neon System Card (2 December 2026) |
| Neon Exec Summary | Titan x Gemini 4 Neon Executive Summary (2 December 2026) |
| `COMPARISON.md` | Cross-reader comparison in this repo: accuracy table, per-type table, McNemar lines, speed and search-depth table, delivery table |
| `runs/claude-opus-5-5-cards/` | Compact cards run (`README.md`, `summary.json`) |
| `runs/gpt-6-1-sol-r5/` | Final development round (`experiment-contract.json`, `summary.json`, `README.md`, `RESULTS.md`, `usage/per-question.csv`) |
| `runs/<reader>/results.csv` | Per-question answers and grades for each reader in the cross-reader study |

## Abstract

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| A1 | 500 questions, ~115k-token histories | Abstract | System Card v7.8 | p.15 | "500 questions … roughly 115,000 tokens across around 40 conversational sessions" |
| A2 | eight models from five labs | Abstract | Opus 5.5 Card | p.1, p.4 Fig. 2 | "eight readers from five model families" |
| A3 | two extraction models (writers) | Abstract | Multi-Model Card | p.11 [10] | DeepSeek V4.1 Flash and GPT-6 Luna |
| A4 | 470/470 gold evidence surfaced | Abstract | Neon Card | p.2, p.7 | also Multi-Model Card p.17 [16], System Card v8.0 p.6 |
| A5 | 89.6%–97.2% | Abstract | Opus 5.5 Card | p.4 | "Every reader sits between 89.6% and 97.2%" |
| A6 | 97.8% (489/500) | Abstract | Multi-Model Card | p.7 | also `runs/claude-opus-5-5-cards/README.md` line 3 |
| A7 | 72% less memory text | Abstract | Multi-Model Card | p.7 | "−72% memory text read 29,812 → 8,453" |
| A8 | 46% lower cost | Abstract | Multi-Model Card | p.7 | "−46% cost per question $0.156 → $0.084" |
| A9 | about 1% (0.81% and 1.26%) | Abstract | System Card v7.8 p.3, p.14; Neon Card p.2 |  | 0.81% Sol/high; 1.26% Neon |
| A10 | 91.72% cache reuse | Abstract | System Card v7.8 | p.3, p.23–25 |  |
| A11 | 996 of 997 quotations exact | Abstract | System Card v7.8 | p.21 | "996 / 997 Exact quotations, 99.9% quotation fidelity" |

## §1 Introduction

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| I1 | three tools (search, scene, recent) | §1 | Multi-Model Card | p.35 [34] | "Tools Titan search, scene, recent" |
| I2 | 72% / 40% / 46%; strict 466→485; 489/500 | §1 | Multi-Model Card | p.7 | also `runs/claude-opus-5-5-cards/README.md` table |
| I3 | eight readers, five labs, 7.6-point band (89.6–97.2%) | §1 | Opus 5.5 Card p.4 |  | 7.6 derived: 97.2 − 89.6 |
| I4 | 470/470; only 6 wrong answers from evidence never surfaced across seven attributed readers | §1 | Multi-Model Card p.17 [16]; System Card v8.0 p.6–7 |  | Multi-Model Card: "6 answers were wrong because the gold evidence never surfaced: GLM 5.3 (3), Haiku (2), Sonnet (1)"; System Card v8.0 adds GPT-6.2 Sol = 0 |
| I5 | 0.81%, 1.26% | §1 | System Card v7.8 p.14; Neon Card p.2 |  |  |
| I6 | 91.72%; 85.4% | §1 | System Card v7.8 | p.25 |  |
| I7 | 996/997 | §1 | System Card v7.8 | p.21 |  |

## §7 Related Work (field context)

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| R1 | Recallium 98.4% | §7 | System Card v7.8 | p.27 | vendor benchmark, Claude Opus 5.5 reader, GPT-4o judge |
| R2 | Exabase M-1 96.4% | §7 | System Card v7.8 | p.27 |  |
| R3 | Maximem Synap 95.6% (478/500) | §7 | System Card v7.8 | p.27 |  |
| R4 | Hindsight 94.6% (473/500) | §7 | System Card v7.8 | p.27 | reader/judge unverified per card |
| R5 | Mastra 93.6% (468/500); published 94.87% macro average | §7 | System Card v7.8 | p.2, p.27 |  |
| R6 | Zep 90.2% (451/500) | §7 | System Card v7.8 | p.27 |  |
| R7 | Mem0 94.4% and 93.4% | §7 | System Card v7.8 | p.27 | "protocol details remain unresolved" |
| R8 | 500 cases; sources reviewed 16 November 2026 | §7 | System Card v7.8 | p.27 |  |
| R9 | ICLR 2025; arXiv:2410.10813 | §7 | System Card v7.8 | p.26 refs [1],[2] |  |
| R10 | Other citation years / arXiv IDs (MemGPT 2310.08560, Mem0 2504.19413, Zep 2501.13956, A-MEM 2502.12110, RAG 2020, Lost-in-the-middle TACL 2024, LoCoMo ACL 2024, RAPTOR ICLR 2024, MemoryBank AAAI 2024) | §7 | bibliographic | — | Standard public citations, not results; full entries are in the paper's References |

## §2 The Titan Architecture

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| H1 | nomic-embed-text:v1.5 | §2 | Multi-Model Card | p.11 [10], p.35 [34] |  |
| H2 | 23,867 conversations (246,750 turns) → 124,340 scenes; 135,191 memories | §2 | Multi-Model Card | p.11 [10] |  |
| H3 | compound anchor example `H&M` | §2 | System Card v7.8 | p.18 |  |
| H4 | date_from 307, date_to 245 of 500 questions (Neon) | §2 | Neon Card | p.9 | also System Card v8.0 p.11 |
| H5 | two-line memory cards (date, kind, text, id, scene) | §2 | Multi-Model Card | p.7 |  |
| H6 | 72% less memory text; 17 fewer format recoveries | §2 | Multi-Model Card p.7 |  | 17 derived: 21 − 4 |
| H7 | search 124 ms → 83 ms | §2 | Multi-Model Card | p.7 | "PR #13 … search 124 ms to 83 ms" |

## §3 Experimental Setup

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| S1 | 500 questions, ~115,000 tokens, ~40 sessions | §3 | System Card v7.8 | p.15 |  |
| S2 | SSU 70, SSA 56, SSP 30, KU 78, MS 133, TR 133; ABS 30 | §3 | Opus 5.5 Card | p.5 | also System Card v7.8 p.4 |
| S3 | 470 answerable, 30 abstention | §3 | Multi-Model Card | p.35 [34] |  |
| S4 | 231 DeepSeek-only, 160 Luna-only, 109 mixed | §3 | Multi-Model Card | p.13 [12], p.35 [34] |  |
| S5 | 135,191 memories, 124,340 scenes | §3 | Multi-Model Card | p.5, p.35 [34] |  |
| S6 | no memory written by Anthropic, Google or Zhipu | §3 | Multi-Model Card | p.11 [10] |  |
| S7 | Development-set paragraph: LongMemEval-S used during development; reported as development-set results | §3 | System Card v8.0 p.22; Opus 5.5 Card p.15; Neon Card p.15 |  | cards: stores and harness were tuned on these 500 questions |
| S7a | Quoted contract constraint "only generic operation changes; no answer-conditioned rules, new feature/tool/agent pass or benchmark-specific vocabulary" | §3 | `runs/gpt-6-1-sol-r5/experiment-contract.json` | line 70 (`constraints`) | verbatim |
| S7e | final round reader GPT-6.1 Sol; judge GPT-6 Astra | §3 | `runs/gpt-6-1-sol-r5/experiment-contract.json` | `reader`, `rubric_judge` fields (lines ~46–58) |  |
| S7f | five readers from three labs with no part in that round or in writing stores | §3 | Multi-Model Card p.15 [14] ("Claude Opus 5.5, Sonnet 5.5 and Haiku 5.5 (Anthropic), Gemini 4 Neon (Google) and GLM 5.3 (Zhipu) had zero write involvement"); `runs/gpt-6-1-sol-r5/experiment-contract.json` (reviewer/advisor/coding/reader/judge are all OpenAI models) |  | DeepSeek excluded because it wrote stores; GPT-6.2 Sol and Terra excluded as same lab as the development reader |
| S7g | 89.6%–97.2% | §3 | Opus 5.5 Card p.4 |  |  |
| S7h | cards −72% (Opus), −81% (GPT-6.2 Sol) | §3 | Multi-Model Card p.7 |  |  |
| S8 | eight readers; routes; high effort / High thinking | §3 | Opus 5.5 Card p.3–4; System Card v8.0 p.3; Multi-Model Card p.31 [30]; `COMPARISON.md` speed and search-depth table |  | Terra and Sol route `codex exec` from `COMPARISON.md` speed table |
| S9 | judge GPT-6.2 Sol, reasoning high; 50 batches of 10 | §3 | Multi-Model Card | p.35 [34] | also System Card v8.0 p.23 |
| S10 | GPT-6.1 Sol/high reader; GPT-6 Astra (high) judge for dual-track run | §3 | System Card v7.8 | p.3, p.15 |  |
| S11 | Titan timer scope | §3 | System Card v7.8 | p.23 |  |
| S12 | (§8) official benchmark judge GPT-4o | §3 | `runs/claude-opus-5-5-cards/README.md` | "How it was scored" paragraph | "The official benchmark uses GPT-4o." |

## §4.1 Cross-model generalization (Table 1, Figure 3)

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| T1-1 | Rubric: Opus 486 (97.2), Neon 480 (96.0), Sonnet 468 (93.6), Sol 467 (93.4), DeepSeek 459 (91.8), GLM 458 (91.6), Haiku 455 (91.0), Terra 448 (89.6) | §4.1, Table 1, Fig. 3 | Opus 5.5 Card | p.16 table | also Neon Card p.16, `COMPARISON.md` accuracy table |
| T1-2 | Strict: 466 (93.2), 480 (96.0), 402 (80.4), 467 (93.4), 454 (90.8), 120 (24.0), 455 (91.0), 448 (89.6) | §4.1, Table 1, Fig. 3 | Opus 5.5 Card | p.16 | also `COMPARISON.md` accuracy table |
| T1-3 | Opus-only / reader-only: Neon 11/5; Sonnet 24/6; Sol 24/5; DeepSeek 32/5; GLM 32/4; Haiku 34/3; Terra 41/3 | §4.1, Table 1, Fig. 3 | `COMPARISON.md` | McNemar lines |  |
| T1-4 | McNemar p: Neon 0.21 (0.2101); Sonnet 0.0014; Sol 0.0005; DeepSeek/GLM/Haiku/Terra < 0.0001 | §4.1, Table 1, Fig. 3 | Opus 5.5 Card | p.4 Fig. 3 | `COMPARISON.md` prints 0.0000 for the last four |
| T1-5 | 7.6 points | §4.1, Table 1, Fig. 3 | derived |  | 97.2 − 89.6 |
| T1-6 | at least 448 of 500 | §4.1, Table 1, Fig. 3 | Opus 5.5 Card p.16 |  | Terra = 448 (minimum) |
| T1-7 | six questions behind | §4.1, Table 1, Fig. 3 | Neon Card | p.4 | "Neon finishes six questions behind" |
| T1-8 | Neon #1 strict, 480, zero format recoveries | §4.1, Table 1, Fig. 3 | Neon Card | p.2 |  |
| T1-9 | Answerable only: Opus 458 vs Neon 450, p = 0.057 | §4.1, Table 1, Fig. 3 | Neon Card | p.4 |  |
| T1-10 | Neon 30/30 abstention | §4.1, Table 1, Fig. 3 | Neon Card | p.4, p.6 |  |
| T1-11 | Haiku $0.0083; ~19× cheaper than Opus $0.156; within 6.2 points; DeepSeek 91.8, GLM 91.6 | §4.1, Table 1, Fig. 3 | Multi-Model Card | p.4, p.27 [26] |  |
| T1-12 | DeepSeek wrote 340 stores (231 + 109) | §4.1, Table 1, Fig. 3 | Multi-Model Card | p.15 [14] |  |
| T1-13 | DeepSeek-only stores: DeepSeek 5th of 6, 93.9%; Opus 98.7, Neon 96.5, GLM 95.7, Sonnet 95.2; Haiku 91.3 | §4.1, Table 1, Fig. 3 | Multi-Model Card | p.12–13 [11–12] | six-reader analysis |
| T1-14 | ceiling 0.0 to 0.6 points | §4.1, Table 1, Fig. 3 | Multi-Model Card | p.15 [14] |  |
| T1-15 | Figure 3 axis 75–100% | §4.1, Table 1, Fig. 3 | Opus 5.5 Card | p.4 | chart spec |

## §4.2 Where the spread lives (Table 2, Figure 4)

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| T2-1 | All 8 rows × 8 columns (SSU, SSA, SSP, KU, MS, TR, ABS, All) | §4.2, Table 2, Fig. 4 | Opus 5.5 Card | p.5 | identical in Neon Card p.6 and Neon Exec Summary p.5; category columns match `COMPARISON.md` per-type table |
| T2-2 | four readers 56/56 SSA; two 70/70 SSU | §4.2, Table 2, Fig. 4 | derived from T2-1 |  | SSA: Opus, Neon, Sol, Haiku; SSU: Opus, GLM |
| T2-3 | MS spread 125 down to 105 | §4.2, Table 2, Fig. 4 | T2-1 |  | Opus 125, Terra 105 |
| T2-4 | 495 of 500 by at least one reader; 5 missed by all eight | §4.2, Table 2, Fig. 4 | Opus 5.5 Card | p.6 | also Neon Card p.7 |
| T2-5 | union ceiling 99.0% | §4.2, Table 2, Fig. 4 | derived |  | 495/500 |
| T2-6 | heatmap colour 85%–100% | §4.2, Table 2, Fig. 4 | Opus 5.5 Card | p.5 | chart spec |

## §4.3 Evidence saturation (Table 3, Figure 5)

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| T3-1 | Surfaced/opened: Opus 450 (95.7)/402 (85.5); Neon 470 (100.0)/469 (99.8); Sonnet 446 (94.9)/333 (70.9); DeepSeek 467 (99.4)/442 (94.0); GLM 449 (95.5)/383 (81.5); Haiku 456 (97.0)/416 (88.5) | §4.3, Table 3, Fig. 5 | Multi-Model Card | p.17 [16] |  |
| T3-2 | Sol 463 (98.5)/437 (93.0) | §4.3, Table 3, Fig. 5 | System Card v8.0 | p.6 |  |
| T3-3 | Wrong full / never surfaced / acc. when surfaced: Opus 9/0/98.00; Neon 20/0/95.74; Sonnet 20/1/95.52; DeepSeek 35/0/92.51; GLM 27/3/93.99; Haiku 34/2/92.54 | §4.3, Table 3, Fig. 5 | Multi-Model Card | p.36 [35] Appendix A |  |
| T3-4 | Sol 30/0/93.52 | §4.3, Table 3, Fig. 5 | System Card v8.0 | p.7 |  |
| T3-5 | Terra not attributed | §4.3, Table 3, Fig. 5 | Multi-Model Card, System Card v8.0 | — | No surfacing data for Terra in any source |
| T3-6 | union 470/470; 6 total | §4.3, Table 3, Fig. 5 | Multi-Model Card p.17 [16]; System Card v8.0 p.6 |  | 3 + 2 + 1 + 0 |
| T3-7 | per reader 446 to 470 | §4.3, Table 3, Fig. 5 | Multi-Model Card | p.17 [16] | Sol (463) is within range |
| T3-8 | four readers had none | §4.3, Table 3, Fig. 5 | derived |  | Opus, Neon, Sol, DeepSeek |
| T3-9 | Neon 20 errors, 0 from missing evidence | §4.3, Table 3, Fig. 5 | Neon Card | p.2, p.7 |  |
| T3-10 | Opus 14 errors: 9 full, 3 partial, 2 abstention; at most 3 (0.6 pp) | §4.3, Table 3, Fig. 5 | Multi-Model Card | p.15 [14] |  |
| T3-11 | 116 of 134 losing answers (86.6%) in split questions | §4.3, Table 3, Fig. 5 | Multi-Model Card | p.19 [18] | six-reader split set (83 questions) |
| T3-12 | Opus 5.0 calls; 450/470; Neon ~20 calls, 470; Opus right on 17 of 20 | §4.3, Table 3, Fig. 5 | Opus 5.5 Card | p.2, p.6 |  |

## §4.4 Compact cards read layer (Table 4, Figure 6)

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| T4-1 | Rubric 486 (97.2) → 489 (97.8) | §4.4, Table 4, Fig. 6 | `runs/claude-opus-5-5-cards/README.md` | table | also Multi-Model Card p.7 |
| T4-2 | Strict 466 (93.2) → 485 (97.0) | §4.4, Table 4, Fig. 6 | `runs/claude-opus-5-5-cards/README.md` | table |  |
| T4-3 | Format recoveries 21 → 4 | §4.4, Table 4, Fig. 6 | Multi-Model Card | p.7 | "only 4 answers needed format recovery, down from 21" |
| T4-4 | Characters 29,812 → 8,453 (−72%) | §4.4, Table 4, Fig. 6 | `runs/claude-opus-5-5-cards/README.md` / Multi-Model Card p.7 |  |  |
| T4-5 | Input tokens 49,595 → 29,627 (−40%) | §4.4, Table 4, Fig. 6 | `runs/claude-opus-5-5-cards/README.md` / Multi-Model Card p.7 |  |  |
| T4-6 | Cost $0.156 → $0.084 (−46%) | §4.4, Table 4, Fig. 6 | Multi-Model Card | p.7 | `runs/claude-opus-5-5-cards/README.md` gives $0.1560 → $0.0844 |
| T4-7 | Wall 18.1 s → 16.5 s | §4.4, Table 4, Fig. 6 | `runs/claude-opus-5-5-cards/README.md` | table | −1.6 s derived |
| T4-8 | Titan calls 5.0 → 5.2 | §4.4, Table 4, Fig. 6 | `runs/claude-opus-5-5-cards/README.md` | table | +0.2 derived; `runs/claude-opus-5-5-cards/summary.json` mean_titan_tool_calls 5.214 |
| T4-9 | +3, +19, −17 | §4.4, Table 4, Fig. 6 | derived |  | 489−486; 485−466; 4−21 |
| T4-10 | Cards per category SSU 70, SSA 56, SSP 30, KU 78, MS 124, TR 131 | §4.4, Table 4, Fig. 6 | `runs/claude-opus-5-5-cards/README.md` | "How it was scored" table | also `runs/claude-opus-5-5-cards/summary.json` by_category |
| T4-11 | 9 gains, 6 losses, McNemar p = 0.607 | §4.4, Table 4, Fig. 6 | `runs/claude-opus-5-5-cards/README.md` | paragraph after table |  |
| T4-12 | ±3–4 questions run-to-run | §4.4, Table 4, Fig. 6 | Multi-Model Card | p.7 |  |
| T4-13 | sibling 490/500 (98.0%) with 463 strict | §4.4, Table 4, Fig. 6 | Multi-Model Card p.7; `runs/claude-opus-5-5-cards/README.md` |  | 463 strict from `runs/claude-opus-5-5-cards/README.md` "An earlier cards pass scored 490/500 with 463 strict" |
| T4-14 | GPT-6.2 Sol cards: −81% (155,316 → 28,921 chars) | §4.4, Table 4, Fig. 6 | Multi-Model Card | p.7 |  |
| T4-15 | search 124 → 83 ms; saves 11.6 s → 8.0 s | §4.4, Table 4, Fig. 6 | Multi-Model Card | p.7 |  |

## §5.1 Internal Titan timing

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| L1 | 272 ms / 33.44 s / 0.81% | §5.1 | System Card v7.8 | p.3, p.14 |  |
| L2 | 2,220 actions; 1,218 searches 108.71 ms; 995 scenes 3.57 ms; 7 recent 5.34 ms | §5.1 | System Card v7.8 | p.14 |  |
| L3 | Neon 1.52 s (1,519.4 ms), 20.21 actions, 120.9 s, 1.26% | §5.1 | Multi-Model Card | p.25 [24], p.38 [37] | also Neon Card p.7 |
| L4 | Neon search 113.97 ms (p95 162.87), scene 7.40, recent 3.52 | §5.1 | Multi-Model Card | p.38 [37] | Neon Card p.7 rounds to 114.0 / 162.9 / 7.4 / 3.5 |
| L5 | 0.75% (GLM) to 3.68% (Haiku), seven readers | §5.1 | Multi-Model Card p.25 [24]; System Card v8.0 p.13 |  | Multi-Model Card six readers 0.75–3.68%; System Card v8.0 adds Sol 2.25% |
| L6 | 5.03 (Opus) vs 20.21 (Neon) actions | §5.1 | Multi-Model Card | p.24 [23] |  |
| L7 | within about 5 ms (108.71 vs 113.97) | §5.1 | Multi-Model Card | p.38 [37] |  |

## §5.2 Prefix caching and token economics (Table 5)

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| T5-1 | Uncached 16,038.26 × $2.00 = $0.03208 | §5.2, Table 5 | System Card v7.8 | p.25 |  |
| T5-2 | Cached 177,743.87 × $0.10 = $0.01777 | §5.2, Table 5 | System Card v7.8 | p.25 |  |
| T5-3 | Output 794.16 × $10.00 = $0.00794; reasoning 34.53 | §5.2, Table 5 | System Card v7.8 | p.25 |  |
| T5-4 | $0.0578 total; $0.3955 uncached; 85.4%; 6.84× | §5.2, Table 5 | System Card v7.8 | p.25 |  |
| T5-5 | zero cache-write tokens; exclusions | §5.2, Table 5 | System Card v7.8 | p.25 |  |
| T5-6 | 193,782 input; 5.45 responses; 91.72% | §5.2, Table 5 | System Card v7.8 | p.23, p.24 | 5.452 responses |
| T5-7 | 35,543 per request; max 85,859 | §5.2, Table 5 | System Card v7.8 | p.24 |  |
| T5-8 | ~115,000-token history | §5.2, Table 5 | System Card v7.8 | p.24 |  |
| T5-9 | Neon $0.3737; $186.87; 73.7% cached; $541.67; 65.5% | §5.2, Table 5 | Multi-Model Card | p.28 [27], p.26 [25] | also System Card v8.0 p.16 |
| T5-10 | Opus 49,595; Neon 337,839 input tokens | §5.2, Table 5 | Multi-Model Card | p.26 [25] |  |

## §5.3 Source grounding and quotation fidelity (Table 6)

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| T6-1 | 406 supported; 2 citation defects; 408 (81.6%) | §5.3, Table 6 | System Card v7.8 | p.21 |  |
| T6-2 | 54 conditional (49 passed, 5 not); 33 underspecified; 5 technical (3 omissions, 1 timeline, 1 stale) | §5.3, Table 6 | System Card v7.8 | p.21 |  |
| T6-3 | 477 (95.4%) rubric | §5.3, Table 6 | System Card v7.8 | p.3, p.21 |  |
| T6-4 | 996/997 (99.9%) | §5.3, Table 6 | System Card v7.8 | p.21 |  |
| T6-5 | 405 both, 72 rubric only, 3 source only, 20 failed both | §5.3, Table 6 | System Card v7.8 | p.22 |  |
| T6-6 | 92 uncredited; 87 ambiguous/conditional; 71 agreed, 16 missed; 5 technical | §5.3, Table 6 | System Card v7.8 | p.22 |  |
| T6-7 | 98.2% SSA (55/56); 90.0% SSU (63/70) | §5.3, Table 6 | System Card v7.8 | p.21 |  |
| T6-8 | Case 002, $5 coupon, Target | §5.3, Table 6 | System Card v7.8 p.22; Multi-Model Card p.21 [20] |  |  |
| T6-9 | Case 002 split by reader (Opus, Sonnet, GLM correct; Neon, DeepSeek, Haiku wrong) | §5.3, Table 6 | Multi-Model Card | p.21 [20] |  |
| T6-10 | 13.8-point gap | §5.3, Table 6 | derived |  | 95.4 − 81.6 |
| T6-11 | later run on the frozen stores: 477/500 rubric, 410/500 (82.0%) source credit | §5.3, Table 6 | `runs/gpt-6-1-sol-r5/README.md` ; `runs/gpt-6-1-sol-r5/RESULTS.md` lines 3–10 (final round 477 / 410; 'Previous best R2' 477 / 408) | Headline: "credits 410 / 500 (82.0%): 409 supported successes plus one supported answer with a quotation error" | **Known discrepancy** with System Card v7.8 (408 = 406 + 2; 54 conditional, 33 underspecified) vs `runs/gpt-6-1-sol-r5/README.md` (410 = 409 + 1; 55 conditional, 31 underspecified). Resolved: System Card v7.8's 408 audit is the earlier run of 12 Nov 2026 (System Card v7.8 p.26 'Titan result source … from the 12 November 2026 run'; RESULTS.md shows 408 = previous best R2). The paper labels Table 6, §4.3, §6.1 and §6.2 numbers as that earlier single-reader evaluation on an earlier code/store snapshot, and names 410/500 as the later run on the frozen stores |

## §6 Discussion

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| D1 | Neon 480/500, 0 recoveries; GLM 458 rubric, 120 (24.0%) strict, 370 recoveries; Sonnet 78 | §6 | Multi-Model Card | p.29 [28] |  |
| D2 | Opus prose before JSON: 0 of 454 (≤5 requests), 19 of 46 beyond | §6 | Opus 5.5 Card | p.8 |  |
| D3 | Neon ≤25 actions: 373/376 (99.2%); >25: 107/124 | §6 | Neon Card | p.10 | quartiles in Multi-Model Card p.40 [39]: 125+135+113 = 373, 126+135+115 = 376 |
| D4 | wrong 34.5 vs right 19.6 actions | §6 | Multi-Model Card | p.40 [39] |  |
| D5 | Neon long investigations won all 19 abstention questions | §6 | Neon Card | p.10 |  |
| D6 | review rule: 362/365 (99.2%) at 77.7% coverage; 17 of 20 errors routed | §6 | Neon Card | p.12 | answerable n = 470 |
| D7 | Opus 6 errors in 455 (1.3%) ≤8 calls; 8 in 45 (17.8%) ≥9 | §6 | Opus 5.5 Card | p.8 |  |
| D8 | Opus uncertainty AUROC 0.949 | §6 | Opus 5.5 Card | p.10 |  |
| D9 | Neon error taxonomy 12 / 6 / 1 / 1 | §6 | Multi-Model Card | p.39 [38] |  |
| D10 | four SSU misses over-literal | §6 | Neon Card | p.6 |  |
| D11 | 90.3% vs 91.4% verbatim quotes in wrong vs right answers | §6 | Neon Card | p.11 |  |
| D12 | Opus 14 errors, 12 multi-session or temporal | §6 | Opus 5.5 Card | p.5 |  |
| D13 | Case 060, Trader Joe's; only Opus and GLM inferred | §6 | Multi-Model Card | p.22 [21] |  |
| D14 | factor of four in actions | §6 | Opus 5.5 Card | p.13 | "Titan calls 5.0 vs 20.2, 4.0×" |
| D15 | 72%–81% text reduction | §6 | Multi-Model Card | p.7 | Opus 72%, Sol 81% |
| D16 | 408/500; 996/997; 91.72%; 470/470; 6; 7.6 | §6 | see T6-1, T6-4, T5-6, T3-6, T1-5 |  |  |

## §8 Limitations

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| X1 | Sol placed fourth of eight | §8 | Opus 5.5 Card | p.4 | "#4" |
| X2 | ±3–4 questions | §8 | Multi-Model Card | p.7 |  |
| X3 | coverage tail: 2 of 6 at six gold events (Opus) | §8 | Opus 5.5 Card | p.12, p.14 | "Full surfacing falls from 99.4% at one gold event to 2 of 6 at six" |
| X4 | official GPT-4o judge | §8 | `runs/claude-opus-5-5-cards/README.md` | scoring paragraph |  |
| X5 | LongMemEval-M, corpora beyond one million tokens (future work, no result) | §8 | Wu et al. 2025, §3.2 (arxiv.org/html/2410.10813) |  | LongMemEval-M: 500 sessions, ~1.5M tokens; stated as future work only |

## Appendix A (Table A1)

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| AA1 | Actions / Titan ms / active s / share for Opus, Neon, Sonnet, DeepSeek, GLM, Haiku | Appendix A, Table A1 | Multi-Model Card | p.25 [24] (ms, s, share); p.24 [23] (actions) |  |
| AA2 | GPT-6.2 Sol 12.03 actions (p.11); 803.1 ms / 35.7 s / 2.25% (p.13) | Appendix A, Table A1 | System Card v8.0 | p.11, p.13 |  |
| AA3 | Input tokens: Opus 49,595; Neon 337,839; Sonnet 60,435; DeepSeek 247,963; GLM 74,328; Haiku 89,498 | Appendix A, Table A1 | Multi-Model Card | p.26 [25] |  |
| AA4 | Sol 164,731 input | Appendix A, Table A1 | System Card v8.0 | p.15 |  |
| AA5 | Costs: Opus $0.156; Neon $0.374 modeled; Sonnet $0.084; DeepSeek/GLM $0 reported; Haiku $0.0083; Sol not priced | Appendix A, Table A1 | Multi-Model Card p.38 [37]; System Card v8.0 p.16 |  |  |
| AA6 | Terra timing/cost omitted | Appendix A, Table A1 | — | `COMPARISON.md` lists Terra mean time 21.3 s but no Titan timer or cost on the same basis, so it is omitted |  |

## Appendix B

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| AB1 | 500 stores; 459-file manifest; temperature 0.1; Luna low; 231/109/160 | Appendix B | Multi-Model Card | p.35 [34] |  |
| AB2 | 50 batches of 10 | Appendix B | Multi-Model Card | p.35 [34] |  |

## Additional rows

| # | Number in paper | Where in paper | Source | Source location | Note |
|---|---|---|---|---|---|
| N1 | four evaluations (cross-reader study; cards run; earlier single-reader evaluation with source audit and cache accounting; evidence-delivery audit) | §1 | Multi-Model Card, `runs/claude-opus-5-5-cards/README.md`, System Card v7.8, Neon Card |  | enumerated in §1 |
| N2 | earlier single-reader run date 12 November 2026 | §3.3, §5.1, Table 5, Table 6 | System Card v7.8 | p.26 | "reader telemetry from the 12 November 2026 run" |
| N3 | repair replays covering 55 histories and 4 scenes | §3.1 | Multi-Model Card | p.11 [10] | "Repair replays GPT-6 Luna (low) 55 histories (+10,496 memories) + 4 scenes (+9)" |
| N4 | Sonnet 157 cases, Haiku 246 cases rerun fresh; Neon paused twice and resumed from saved turns | §3.2 | Multi-Model Card | p.32 [31] | also `COMPARISON.md` Caveats |
| N5 | Answerable correct: Opus 458, Neon 450, Sonnet 445, Sol 440, DeepSeek 435, GLM 438, Haiku 430 | Table 3 | Opus 5.5 Card | p.16 |  |
| N6 | Wrong, partial evidence: Opus 3, Neon 0, Sonnet 4, Sol 0, DeepSeek 0, GLM 2, Haiku 4 | Table 3 | derived |  | (470 − N5) − full − none, using T3-3/T3-4; Opus 3 matches Multi-Model Card p.15 [14] |
| N7 | 13 partial-evidence wrong answers; 175 full-evidence wrong answers (seven readers) | §4.3, Table 3, Fig. 5 | derived |  | 3+4+2+4; 9+20+20+30+35+27+34 |
| N8 | 83 split questions; 116 / 12 / 6 of 134 (six-reader) | §4.3 | Multi-Model Card | p.8 [07], p.19 [18] |  |
| N9 | abstention narrows gap by two (30 vs 28) | §4.1 | Neon Card p.4 |  | derived 30 − 28 |
| N10 | GLM 125 clean answers, 120 strict-correct | §6.1 | `COMPARISON.md` delivery table / Multi-Model Card p.29 [28] |  | derived 500 − 370 − 5 = 125 |
| N11 | Opus AUROC 0.949 on 434 answerable questions with parseable level | §6.2 | Opus 5.5 Card | p.10 | "n = 434" |
| N12 | Case 002: GPT-6.2 Sol and GPT-6.1 Terra graded correct; five of eight correct | §5.3 | `runs/gpt-6-2-sol/results.csv` and `runs/gpt-6-1-terra/results.csv`, line 4 (`claude_label` = yes) |  | plus Opus, Sonnet, GLM from Multi-Model Card p.21 [20] |
| N13 | cards configuration included a tool-description change; 4 recoveries from an invented output tool | §2.3, §4.4 | `runs/claude-opus-5-5-cards/README.md` | paragraph after table; "How it was scored" |  |
| N14 | Neon review trigger is "a review trigger, not an auto-abstain" | §6.2 | Neon Card | p.12 |  |
| N15 | Neon quote-match 90.3% vs 91.4% measured against Titan output (heuristic) | §6.3 | Neon Card | p.11 |  |
| N17 | Sonnet 5 empty finals after non-existent tool calls, 2 malformed | §6.1 | Multi-Model Card | p.32 [31] |  |
| N18 | DeepSeek fifth of six on its own partition; no 2x2 same-agent write-and-read control | §4.1, §8 | Multi-Model Card | p.13 [12], p.33 [32] |  |
| N16 | Figure 5 zero axis; Figure 6 five groups indexed to 100 | Fig. 5, Fig. 6 | — | — | author-chosen chart settings (Multi-Model Card p.18 [17] also uses a zero axis) |
| V5-1 | 3,290 attributed reader-questions | §1, §4.3, §6, §9 | derived from Table 3 (Multi-Model Card p.36 [35]; System Card v8.0 p.6–7) |  | 7 attributed readers × 470 answerable questions |
| V5-2 | 194 attributed wrong answers (175 full + 13 partial + 6 none) | §4.3, Table 3, Fig. 5 | derived from Table 3 (Multi-Model Card p.36 [35]; System Card v8.0 p.6–7) |  | Exact sum across 7 attributed readers |
| V5-3 | Case 288; Saturday, March 4, 2023; crystal chandelier from aunt | §2.4 Box 2 | Neon Card p.11; `runs/gemini-4-neon/run/case-288/tools.jsonl.gz` lines 2, 5, 13; `runs/gemini-4-neon/run/case-288/answer.json`; `runs/gemini-4-neon/results.csv` line 290 |  | Pre-opening search "jewelry gift received Saturday" (line 2) surfaced chandelier first; scene opened line 5; exact "jewelry" search at line 13 |
| V5-4 | 91.0%–97.2% (five readers from three uninvolved labs) | §3.1 | Opus 5.5 Card p.16 (Table 1) |  | Opus 97.2%, Neon 96.0%, Sonnet 93.6%, GLM 91.6%, Haiku 91.0% (excludes OpenAI & DeepSeek) |
| V5-5 | under 4% of active reader time (0.75%–3.68%) | Abstract, §5.1, §9 | Multi-Model Card p.25 [24]; System Card v8.0 p.13 (Table A1) |  | Upper bound over all 7 timed cross-reader runs (max Haiku 3.68%) |
| V5-6 | 91%+ (lightweight models) | §4.1 | Opus 5.5 Card p.16; Multi-Model Card p.4, p.27 [26] |  | Haiku 91.0%, GLM 91.6%, DeepSeek 91.8% |
| V5-7 | 5.26 ms search-latency difference (earlier Sol vs. Neon) | §5.1 | derived from System Card v7.8 p.14 (108.71 ms) & Multi-Model Card p.38 [37] (113.97 ms) |  | Scoped strictly to those two runs |
| V5-8 | Opus 12 answerable errors (9 full, 3 partial, 0 none) + 2 abstention errors | §4.3 | Multi-Model Card p.15 [14], p.36 [35] |  | Separates answerable attribution from abstention misses |

## Known source discrepancies

- **Strict source credit, 408 vs 410.** System Card v7.8 reports 408/500 (406 supported + 2 citation defects; 54 conditional, 33 underspecified) for the earlier single-reader run of 12 November 2026. `runs/gpt-6-1-sol-r5/README.md` and `runs/gpt-6-1-sol-r5/RESULTS.md` report 410/500 (409 + 1; 55 conditional, 31 underspecified) for a later run on the frozen stores, where the earlier 408 appears as the previous best. The paper labels Table 6 and the related text as the earlier evaluation and names 410/500 as the later run (row T6-11).
- **Sol/high reader time.** System Card v7.8 p.3 gives 33.44 s mean native reader turn and 4.44 Titan actions; `runs/gpt-6-1-sol-r5/README.md` gives 31.95 s mean reader time and 4.27 search/scene/recent calls, derived from a different file (`runs/gpt-6-1-sol-r5/usage/per-question.csv`). The paper uses System Card v7.8's definitions and values throughout.
