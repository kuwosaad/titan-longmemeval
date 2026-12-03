<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/titan-logo-white.svg">
    <img src="assets/titan-logo-dark.svg" alt="Titan" width="72">
  </picture>
</p>

<h1 align="center">Titan Memory on LongMemEval-S</h1>

<p align="center"><b>One memory. Any model. Up to 97.8%.</b></p>

<p align="center">
  <a href="docs/titan-system-card.pdf">📄 System card (41-page PDF)</a> ·
  <a href="#titan-with-every-model">All eleven models</a> ·
  <a href="#how-titan-works">How Titan works</a> ·
  <a href="#check-it-yourself">Check it yourself</a>
</p>

Titan gives AI agents long-term memory. To test it, we built Titan memory for every one of the 500 LongMemEval-S questions once, froze it, and then handed it to **eleven different models from five AI labs**. Each model answered every question using nothing but Titan.

**New published high score.** Claude Opus 5.5 answered **489 of 500 (97.8%)** with Titan’s newer cards read layer. Compact memory cards, short scene transcripts, and a read cache reduced the text Titan returned by about **72%**, reader input tokens by **40%**, and reader cost by **46%**. The three-question gain over 97.2% is within the roughly ±3–4-question run-to-run variation. [Open the cards run](runs/claude-opus-5-5-cards/)

Page 7 of the updated system card shows what changed in the cards read layer and how the new run compares. [Read the system card](docs/titan-system-card.pdf)

The original eleven-model comparison scored between **89.6% and 97.2%**. Every answer, memory lookup, and grade from that comparison and the new run is available here.

---

A follow-up on the same 500 questions measured how compact reads changed the amount of text Titan sends, along with accuracy, token use, and cost. [See the compact read results](docs/compact-reads.md).

## What the runs show

### 1. Claude Opus 5.5 on the original read layer

Claude Opus 5.5 + Titan answered 486/500 questions correctly (97.2%). It needed about **5 memory lookups and 18 seconds per question**. → [See all 500 answers](runs/claude-opus-5-5/)

### 2. Works with any model

The same frozen Titan memory was read by Claude, GPT, Gemini, DeepSeek and GLM models. None of them needed any changes to Titan, and every one landed in a narrow 89.6–97.2% band. Titan is not tuned to one model. The memory is the constant, and any capable model can use it.

<p align="center"><img src="assets/titan-finds-model-decides.png" alt="Titan finds, the model decides" width="820"></p>

Titan's job is to find the right evidence quickly. How a model investigates is up to the model. Claude Opus 5.5 works narrowly and in sequence, while Gemini 4 Neon fans out in parallel. Both reach the top two scores on the same memory.

<p align="center"><img src="assets/two-ways-to-investigate.png" alt="Two ways to investigate: narrow sequential vs broad parallel" width="820"></p>

### 3. Write once, read anywhere

The memories were extracted by **DeepSeek V4.1 Flash and GPT-6 Luna**. Claude Opus 5.5, Gemini 4 Neon, GPT-6.2 Astra and others then read those memories, and several scored higher than DeepSeek itself. Of the 500 stores, DeepSeek alone wrote 231. On those stores, **six models that never wrote a single memory read them better than DeepSeek did**, and Claude Opus 5.5 scored 98.7%. The writer gets no home advantage. A memory saved through one agent is usable by every other agent.

<p align="center"><img src="assets/write-once-read-anywhere.png" alt="Write once, read anywhere: two writer models, 500 frozen stores, six readers" width="860"></p>
<p align="center"><sub>From the system card: the six-reader core analysis on the same frozen stores (135,191 memories, 124,340 verbatim scenes).</sub></p>

### 4. Small models get strong memory

Claude Haiku 5.5 + Titan scored **91.0%** at about **$0.008 per question**. Even the lowest score among the eleven models was 89.6%.

### 5. Better than pasting the whole history into the prompt

Same model (GPT-6 Luna), same judge, same 500 questions:

| Setup | Correct |
|---|---:|
| **With Titan** | **465/500 (93.0%)** |
| No Titan: the model gets the entire chat history in its prompt | 461/500 (92.2%) |
| Titan, but without access to the original conversations | 446/500 (89.2%) |

Titan matched, and slightly beat, giving the model everything, even though the model read only what it retrieved. Letting the model open the exact original conversation behind a memory added **19 correct answers**. That is Titan's core design: compact memories that point back to the verbatim source. → [All three setups](runs/gpt-6-luna/)

---

## How Titan works

Titan keeps two layers for every conversation. It stores **verbatim scenes**, the original conversation saved word for word with no model rewriting it. On top of those it keeps **compact memories** extracted from them, and each memory links back to the scene it came from.

<p align="center"><img src="assets/save-path.png" alt="Save path: conversation scenes, capture side details, create memories, keep source links" width="640"></p>

When an agent searches, Titan returns memories *and* raw passages as leads. The agent then opens the original evidence instead of trusting a summary.

<p align="center"><img src="assets/retrieval.png" alt="Search candidates lead to source scenes, then to the original evidence" width="640"></p>

**Retrieval wasn't the bottleneck.** For all 470 answerable questions, Titan surfaced the gold evidence to at least one reader. In the system card's six-reader analysis of questions where readers disagreed, 116 of the 134 wrong answers came from a model that already had all the evidence in hand. Most errors happen after retrieval, in the model's reasoning.

<p align="center"><img src="assets/evidence-to-answer.png" alt="From evidence to answer: 470/470 gold evidence surfaced; errors happen after retrieval" width="820"></p>

The full methodology, per-model analysis and more diagrams are in the [system card](docs/titan-system-card.pdf).

---

## Titan with every model

### Newer Titan read layer

| Model with Titan | Lab | Correct | Time / question | Memory lookups / question | Full run |
|---|---|---:|---:|---:|---|
| Claude Opus 5.5 (cards read layer) | Anthropic | **489/500 · 97.8%** | 16.5 s | 5.2 | [open](runs/claude-opus-5-5-cards/) |

### Original Titan read layer

<p align="center"><img src="assets/leaderboard-rubric-vs-strict.png" alt="Leaderboard bar chart of rubric accuracy versus strict delivery: Claude Opus 5.5 97.2%, Gemini 4 Neon 96.0%, Claude Sonnet 5.5 93.6% (strict 80.4%), DeepSeek V4.1 Flash 91.8%, GLM 5.3 91.6% (strict 24.0%), Claude Haiku 5.5 91.0%; GPT-6.1 Sol 95.4% shown as a reference graded by a different judge" width="860"></p>
<p align="center"><sub>From the system card (Figure 1): the six-reader core analysis on one judge. Teal marks show strict delivery, which counts answers that needed format recovery as wrong.</sub></p>

| Model with Titan | Lab | Correct | Time / question | Memory lookups / question | Full run |
|---|---|---:|---:|---:|---|
| Claude Opus 5.5 | Anthropic | **486/500 · 97.2%** | 18 s | 5.0 | [open](runs/claude-opus-5-5/) |
| Gemini 4 Neon | Google | **480/500 · 96.0%** | 145 s\* | 20.2 | [open](runs/gemini-4-neon/) |
| GPT-6.1 Sol † | OpenAI | **477/500 · 95.4%** | 32 s | 4.3 | [open](runs/gpt-6-1-sol-r5/) |
| Claude Sonnet 5.5 | Anthropic | **468/500 · 93.6%** | 13 s | 5.9 | [open](runs/claude-sonnet-5-5/) |
| GPT-6.2 Astra | OpenAI | **468/500 · 93.6%** | 25 s | 5.4 | [open](runs/gpt-6-2-astra/) |
| GPT-6.2 Sol | OpenAI | **467/500 · 93.4%** | 36 s | 12.0 | [open](runs/gpt-6-2-sol/) |
| GPT-6 Luna † | OpenAI | **465/500 · 93.0%** | 86 s | 10.8 | [open](runs/gpt-6-luna/) |
| DeepSeek V4.1 Flash | DeepSeek | **459/500 · 91.8%** | 51 s | 12.9 | [open](runs/deepseek-v4-1-flash/) |
| GLM 5.3 | Zhipu | **458/500 · 91.6%** | 71 s | 7.6 | [open](runs/glm-5-3/) |
| Claude Haiku 5.5 | Anthropic | **455/500 · 91.0%** | 18 s | 8.5 | [open](runs/claude-haiku-5-5/) |
| GPT-6.1 Terra | OpenAI | **448/500 · 89.6%** | 21 s | 6.0 | [open](runs/gpt-6-1-terra/) |

\*Includes waiting on API rate limits.
† Graded by a different judge (see [How it was tested](#how-it-was-tested)). GPT-6.1 Sol is the original Titan R5 run.

### By question type

LongMemEval tests the hard parts of memory: facts that change over time, questions that span many sessions, and reasoning about when things happened.

| Question type | n | Opus 5.5 | Neon | 6.1 Sol † | Sonnet 5.5 | Astra | 6.2 Sol | Luna † | DeepSeek | GLM | Haiku 5.5 | Terra |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Knowledge updates (facts that changed) | 78 | 76 | **78** | 77 | 72 | 74 | 76 | 77 | 72 | 71 | 71 | 74 |
| Multi-session reasoning | 133 | **125** | 123 | 120 | 118 | 115 | 116 | 114 | 117 | 114 | 113 | 105 |
| Temporal reasoning | 133 | **129** | 128 | 126 | 126 | 125 | 123 | 122 | 123 | 120 | 125 | 119 |
| What the user said | 70 | **70** | 66 | 69 | 69 | 68 | 67 | **70** | 66 | **70** | 66 | 67 |
| What the assistant said | 56 | **56** | **56** | **56** | 55 | **56** | **56** | **56** | 55 | 55 | **56** | 55 |
| User preferences | 30 | **30** | 29 | 29 | 28 | **30** | 29 | 26 | 26 | 28 | 24 | 28 |

---

## Check it yourself

Every model folder has:

- **`README.md`**: how that model was run and how it scored.
- **`CASES.md`**: all 500 questions, each marked ✅ or ❌, with a link to the full record. Wrong answers are listed first.
- **`run/case-NNN/`**: for every question:
  - `question.json`: the question
  - `answer.json`: the model's answer, with citations to the original conversation
  - `tools.jsonl.gz`: every Titan lookup and what it returned
  - `events.jsonl.gz`: the model's full trace
- **`run/evaluation/`**: the judge's inputs and verdicts.

```sh
# See exactly what Titan returned for question 0
gunzip -c runs/claude-opus-5-5/run/case-000/tools.jsonl.gz | head
```

More statistics, including significance tests and answer-format details, are in [COMPARISON.md](COMPARISON.md).

---

## How it was tested

- **Benchmark:** LongMemEval-S, all 500 questions. Each question comes with about 40 earlier chat sessions to remember.
- **Memory:** one Titan store per question, built once and then frozen and hash-verified. Every model read the same stores through the same three tools: `search`, `scene` (open the original conversation) and `recent`.
- **Answer attempts:** each question got one answer attempt within each run, and every question counts. The cards comparison repeats the benchmark as a separate run.
- **Grading:** the LongMemEval rubric. Nine original runs and the cards run share one judge, GPT-6.2 Sol at high effort. The two earlier runs marked † used GPT-6 Astra (GPT-6.1 Sol) and GPT-6.1 Terra (GPT-6 Luna).

**Being upfront about the limits:**

- Scores measure the model and Titan together.
- GPT-6.2 Sol is both a judge and one of the models it graded.
- Some models occasionally wrapped their JSON answer in extra text; those answers were parsed and graded. Counting them as failures gives strict scores of Opus 466, Sonnet 402, DeepSeek 454 and GLM 120. The other runs are unchanged. Details are in each model's README.
- Some runs were interrupted by usage or billing limits and resumed. Each affected model's README explains how.
- The memory stores (~18 GB) and the public LongMemEval chat histories are not included. Local file paths in the logs were replaced with placeholders.
