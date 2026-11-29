# Round 5: Luna 6 Titan comparison

Complete.

Source: exact frozen `titan-repair-round5`, the run scored 477/500 (95.4%). Reader: Luna6/xhigh. Judge: Terra6.1/high. Fresh separate sessions for every answer and grade.

| Condition | Answers | Grades | Correct | Accuracy | Mean reader seconds |
|---|---:|---:|---:|---:|---:|
| baseline | 500 | 500 | 461 | 92.2% | 19.54 |
| no_scene | 500 | 500 | 446 | 89.2% | 92.21 |
| full | 500 | 500 | 465 | 93.0% | 86.05 |

Both Titan conditions use byte-identical prompts, the verbatim frozen R5 workflow, and identical cloned R5 stores. The unmodified R5 tool wrapper implements all actions. The no-scene condition disables only scene opening and neighbor navigation; native source passages returned by R5 search remain available. Baseline receives all original conversation history.

A thin MCP transport maps tools to the original wrapper; its outputs were checked against the original CLI, including source-passage search, scene projection and neighbors. The same transport note appears in both Titan prompts. All 459 code files and 500 logical stores were verified before dispatch.

These repeatedly inspected benchmark cases are not a new held-out evaluation. Scores are Terra judgments using the frozen official rubric, not the original Astra judge or upstream GPT-4o. Runtime is complete client wall time including startup; ingestion and grading are separate. Reported tokens include repeated context and cached input, and are not dollar cost. Raw answers, labels, failures and model settings are retained.

[Contract](contract.json) · [Source identity](source-identity.json) · [Preflight](PREFLIGHT.json) · [Summary](summary.json) · [Per-question CSV](results.csv) · [Paired changes](paired.json)

## Final result

Full Titan: 465/500 (93.0%). Without Titan, full history: 461/500 (92.2%). Scene opening disabled: 446/500 (89.2%). Scene access gained 19 net correct answers (+3.8 points): 28 recoveries and nine regressions. Full Titan gained four net answers (+0.8 points) over the full-history baseline: 14 recoveries and ten regressions. These are one-run observed differences, not a demonstrated general superiority claim.

Five reader responses remain administrative zeros: malformed JSON in baseline cases 197 and 370; invalid citation fields in no-scene cases 63 and 95; unavailable-tool response in no-scene case 318. All remain in their 500-case denominators. There were no remaining judge-delivery failures.

Baseline ingestion accepts the citation array allowed by its original prompt, including text citations without Titan scene IDs. Full JSON answer content and raw responses were preserved; malformed JSON was not repaired. Both Titan arms retain the original frozen R5 parser. See [baseline format amendment](baseline-format-amendment.json).

User interruptions and provider failures stopped some attempts before a captured final answer. Their files were archived, completed answers retained, and only unfinished jobs resumed. Completed-run scores above use the completed deliveries. [Strict original-attempt sensitivity](attempt-sensitivity.json) instead counts affected cases as zero. No captured valid answer was regenerated. One baseline case made two empty catalog lookups, which returned no source evidence; both are disclosed in the integrity audit.

[Final integrity](integrity-final.json) · [Reader completion](reader-completion.json) · [Per-question results](results.csv)
