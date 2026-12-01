# Claude Opus 5.5 with the Titan cards read layer

Claude Opus 5.5 answered **489 of 500 LongMemEval-S questions correctly (97.8%)**. The strict score was **485/500 (97.0%)**, and the reader averaged **16.5 seconds per question**. [Browse all 500 cases](CASES.md)

| Per question | [Original Titan read layer](../claude-opus-5-5/) | Cards read layer |
| --- | ---: | ---: |
| Correct | 486/500 (97.2%) | 489/500 (97.8%) |
| Strict delivery | 466/500 (93.2%) | 485/500 (97.0%) |
| Characters returned by Titan | 29,812 | 8,453 |
| Reader input tokens, including cached input | 49,595 | 29,627 |
| Reader cost reported by Claude CLI | $0.1560 | $0.0844 |
| Reader wall time | 18.1 s | 16.5 s |
| Titan tool calls | 5.0 | 5.2 |

This run used about **72% less text from Titan, 40% fewer input tokens, and 46% less reader cost**. The accuracy gain was three questions, within the roughly ±3–4-question variation observed when repeating the cards setup. The paired comparison had nine gains and six losses (exact McNemar p = 0.607). An earlier cards pass scored 490/500 with 463 strict. The final pass followed a tool-description change and needed four format recoveries, down from 30 on that earlier pass.

## How it ran

Claude Opus 5.5 ran at high effort in a separate reader session for each question, against the same 500 frozen Titan R5 memory stores used in the original comparison. This run used a newer Titan read layer with compact memory cards, short scene transcripts, and caching for repeated reads. The reader could search, list recent memories, and open source scenes. It received the question and reference date and answered with citations. The full development set was used to tune Titan R5, so this is a development-set comparison.

## How it was scored

GPT-6.2 Sol at high effort graded the answers with the LongMemEval rubric, matching the judge on the original Claude Opus 5.5 run. The official benchmark uses GPT-4o. Four answers were recovered from valid answer data in the trace after the reader used an invented output tool. They count as wrong under strict delivery. Every case produced an answer or could be recovered, and grading reported zero infrastructure failures.

| Question type | Correct |
| --- | ---: |
| Knowledge update | 78/78 |
| Multi-session | 124/133 |
| Single-session, assistant | 56/56 |
| Single-session, preference | 30/30 |
| Single-session, user | 70/70 |
| Temporal reasoning | 131/133 |

The [case index](CASES.md), [results CSV](results.csv), and [evaluation records](run/evaluation/) include the answers, labels, and judge inputs. Per-case tool and event logs use gzip, as in the original runs.

```sh
gunzip -c run/case-000/tools.jsonl.gz
```

Paths, local identifiers, and email addresses are replaced with placeholders in the public copy. The freeze manifests retain the original run's hashes. Two judge input batches therefore have different bytes in this public copy. The memory databases are omitted.
