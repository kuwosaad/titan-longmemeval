# Paired repair evaluation

Counts are out of each group’s full case count. Targeted cases were selected using prior outcomes; untouched source cases are not a held-out set.

| Group | N | Rubric yes old → new | Rubric improved / regressed | Source credit old → new | Source improved / regressed | Administrative zeros |
|---|---:|---:|---:|---:|---:|---:|
| all | 500 | 445 → 477 | 36 / 4 | 389 → 410 | 35 / 14 | 0 |
| targeted | 0 | 0 → 0 | 0 / 0 | 0 → 0 | 0 / 0 | 0 |
| untouched_source_cases | 500 | 445 → 477 | 36 / 4 | 389 → 410 | 35 / 14 | 0 |
| category:knowledge-update | 78 | 66 → 77 | 11 / 0 | 60 → 68 | 9 / 1 | 0 |
| category:multi-session | 133 | 110 → 120 | 11 / 1 | 88 → 92 | 9 / 5 | 0 |
| category:single-session-assistant | 56 | 52 → 56 | 4 / 0 | 52 → 55 | 4 / 1 | 0 |
| category:single-session-preference | 30 | 29 → 29 | 0 / 0 | 30 → 29 | 0 / 1 | 0 |
| category:single-session-user | 70 | 68 → 69 | 2 / 1 | 60 → 62 | 2 / 0 | 0 |
| category:temporal-reasoning | 133 | 120 → 126 | 8 / 2 | 99 → 104 | 11 / 6 | 0 |

Source credit includes supported successes and supported answers with quote errors; statuses and evidence details are in report.json. Conditional answers and source gaps remain separate; neither is automatically a hallucination.

Citation, opened annotated-turn, tool-call, and returned-character counts are in report.json. Actual token usage and monetary cost are unknown unless separately recorded; no cost is inferred from characters.
