# Paired repair evaluation

Counts are out of each group’s full case count. Targeted cases were selected using prior outcomes; untouched source cases are not a held-out set.

| Group | N | Rubric yes old → new | Rubric improved / regressed | Source credit old → new | Source improved / regressed | Administrative zeros |
|---|---:|---:|---:|---:|---:|---:|
| all | 500 | 475 → 477 | 4 / 2 | 410 → 410 | 9 / 9 | 0 |
| targeted | 0 | 0 → 0 | 0 / 0 | 0 → 0 | 0 / 0 | 0 |
| untouched_source_cases | 500 | 475 → 477 | 4 / 2 | 410 → 410 | 9 / 9 | 0 |
| category:knowledge-update | 78 | 76 → 77 | 1 / 0 | 67 → 68 | 1 / 0 | 0 |
| category:multi-session | 133 | 120 → 120 | 1 / 1 | 90 → 92 | 6 / 4 | 0 |
| category:single-session-assistant | 56 | 56 → 56 | 0 / 0 | 56 → 55 | 0 / 1 | 0 |
| category:single-session-preference | 30 | 29 → 29 | 0 / 0 | 30 → 29 | 0 / 1 | 0 |
| category:single-session-user | 70 | 69 → 69 | 0 / 0 | 62 → 62 | 0 / 0 | 0 |
| category:temporal-reasoning | 133 | 125 → 126 | 2 / 1 | 105 → 104 | 2 / 3 | 0 |

Source credit includes supported successes and supported answers with quote errors; statuses and evidence details are in report.json. Conditional answers and source gaps remain separate; neither is automatically a hallucination.

Citation, opened annotated-turn, tool-call, and returned-character counts are in report.json. Actual token usage and monetary cost are unknown unless separately recorded; no cost is inferred from characters.
