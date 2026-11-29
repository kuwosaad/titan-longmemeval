"""Aggregate independent question-level results without changing any verdict."""
import csv
import statistics
from settings import *

def build():
    scorer=load(ORIGINAL/'private/scorer.json');rows=[];summary={}
    for arm in ARMS:
        results=[]
        for n in range(500):
            p=case_dir(arm,n)/'receipt.json';j=ROOT/'judges'/arm/f'case-{n:03}'/'receipt.json'
            if not p.exists():continue
            r=load(p);grade=load(j) if j.exists() else {}
            row={'case':n,'question_id':scorer[n]['question_id'],'question_type':scorer[n]['question_type'],
                 'arm':arm,'reader_error':r.get('error'),'judge_error':grade.get('error'),
                 'correct':grade.get('effective_correct'),'label':grade.get('raw_label'),
                 'seconds':r['wall_seconds'],'tool_calls':r['tool_calls'],**r['usage']}
            rows.append(row);results.append(row)
        summary[arm]={'answers':len(results),'grades':sum(d['correct'] is not None for d in results),
             'correct':sum(d['correct'] is True for d in results),'reader_failures':sum(bool(d['reader_error']) for d in results),
             'judge_failures':sum(bool(d['judge_error']) and not d['reader_error'] for d in results),
             'accuracy':sum(d['correct'] is True for d in results)/500,
             'mean_seconds':statistics.mean(d['seconds'] for d in results) if results else None,
             'median_seconds':statistics.median(d['seconds'] for d in results) if results else None,
             'tokens':{key:sum(d.get(key,0) for d in results) for key in ['input_tokens','cached_input_tokens','output_tokens','reasoning_output_tokens']},
             'by_type':{kind:{'answered':sum(d['question_type']==kind for d in results),'correct':sum(d['question_type']==kind and d['correct'] is True for d in results)} for kind in sorted({g['question_type'] for g in scorer})}}
    paired={};idx={(d['case'],d['arm']):d for d in rows}
    for before,after in [('baseline','full'),('no_scene','full'),('baseline','no_scene')]:
        matches=[(idx[n,before],idx[n,after]) for n in range(500) if (n,before) in idx and (n,after) in idx and idx[n,before]['correct'] is not None and idx[n,after]['correct'] is not None]
        paired[before+'_to_'+after]={'pairs':len(matches),'wrong_to_right':sum(not a['correct'] and b['correct'] for a,b in matches),
                                  'right_to_wrong':sum(a['correct'] and not b['correct'] for a,b in matches)}
    save(ROOT/'summary.json',summary);save(ROOT/'paired.json',paired)
    if rows:
        keys=list(dict.fromkeys(k for d in rows for k in d))
        with (ROOT/'results.csv').open('w') as f:
            w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
    complete=all(d['answers']==500 and d['grades']==500 for d in summary.values())
    text='# Round 5: Luna 6 Titan comparison\n\n'+('Complete.' if complete else 'In progress. Accuracy is pending until all grades are accounted for.')+'\n\n'
    text+='Source: exact frozen `titan-repair-round5`, the run scored 477/500 (95.4%). Reader: Luna6/xhigh. Judge: Terra6.1/high. Fresh separate sessions for every answer and grade.\n\n'
    text+='| Condition | Answers | Grades | Correct | Accuracy | Mean reader seconds |\n|---|---:|---:|---:|---:|---:|\n'
    for arm,d in summary.items():
        acc=f"{d['accuracy']:.1%}" if complete else 'pending';seconds=f"{d['mean_seconds']:.2f}" if d['mean_seconds'] is not None else '—'
        text+=f"| {arm} | {d['answers']} | {d['grades']} | {d['correct']} | {acc} | {seconds} |\n"
    text+='\nBoth Titan conditions use byte-identical prompts, the verbatim frozen R5 workflow, and identical cloned R5 stores. The unmodified R5 tool wrapper implements all actions. The no-scene condition disables only scene opening and neighbor navigation; native source passages returned by R5 search remain available. Baseline receives all original conversation history.\n\n'
    text+='A thin MCP transport maps tools to the original wrapper; its outputs were checked against the original CLI, including source-passage search, scene projection and neighbors. The same transport note appears in both Titan prompts. All 459 code files and 500 logical stores were verified before dispatch.\n\n'
    text+='These repeatedly inspected benchmark cases are not a new held-out evaluation. Scores are Terra judgments using the frozen official rubric, not the original Astra judge or upstream GPT-4o. Runtime is complete client wall time including startup; ingestion and grading are separate. Reported tokens include repeated context and cached input, and are not dollar cost. Raw answers, labels, failures and model settings are retained.\n\n'
    text+='[Contract](contract.json) · [Source identity](source-identity.json) · [Preflight](PREFLIGHT.json) · [Summary](summary.json) · [Per-question CSV](results.csv) · [Paired changes](paired.json)\n'
    (ROOT/'report.md').write_text(text)
    return summary

if __name__=='__main__':
    import json
    print(json.dumps(build(),indent=2))
