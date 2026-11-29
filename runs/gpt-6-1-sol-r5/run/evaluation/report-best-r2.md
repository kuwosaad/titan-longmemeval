# Paired repair evaluation

Counts are out of each group’s full case count. Targeted cases were selected using prior outcomes; untouched source cases are not a held-out set.

| Group | N | Rubric yes old → new | Rubric improved / regressed | Source credit old → new | Source improved / regressed | Administrative zeros |
|---|---:|---:|---:|---:|---:|---:|
| all | 500 | 477 → 477 | 3 / 3 | 408 → 410 | 13 / 11 | 0 |
| targeted | 0 | 0 → 0 | 0 / 0 | 0 → 0 | 0 / 0 | 0 |
| untouched_source_cases | 500 | 477 → 477 | 3 / 3 | 408 → 410 | 13 / 11 | 0 |
| category:knowledge-update | 78 | 75 → 77 | 2 / 0 | 66 → 68 | 3 / 1 | 0 |
| category:multi-session | 133 | 121 → 120 | 0 / 1 | 90 → 92 | 6 / 4 | 0 |
| category:single-session-assistant | 56 | 56 → 56 | 0 / 0 | 55 → 55 | 0 / 0 | 0 |
| category:single-session-preference | 30 | 29 → 29 | 0 / 0 | 27 → 29 | 2 / 0 | 0 |
| category:single-session-user | 70 | 69 → 69 | 0 / 0 | 63 → 62 | 0 / 1 | 0 |
| category:temporal-reasoning | 133 | 127 → 126 | 1 / 2 | 107 → 104 | 2 / 5 | 0 |

Source credit includes supported successes and supported answers with quote errors; statuses and evidence details are in report.json. Conditional answers and source gaps remain separate; neither is automatically a hallucination.

Citation, opened annotated-turn, tool-call, and returned-character counts are in report.json. Actual token usage and monetary cost are unknown unless separately recorded; no cost is inferred from characters.
