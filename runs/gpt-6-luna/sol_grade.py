"""Independent Sol/high regrading; never reads Terra labels or changes answers."""
import argparse
import concurrent.futures
import re
import engine
import settings as s

def grade(task):
    case,arm=task
    target=s.ROOT/'sol-judges'/arm/f'case-{case:03}';target.mkdir(parents=True,exist_ok=True)
    if (target/'receipt.json').exists():return s.load(target/'receipt.json')
    reader=s.case_dir(arm,case);rr=s.load(reader/'receipt.json')
    if rr['error']:
        result={'case':case,'arm':arm,'error':'reader_'+rr['error'],'raw_label':None,'effective_correct':False}
    else:
        gold=s.load(s.ORIGINAL/'private/scorer.json')[case];assert gold['caseid']==f'case-{case:03}'
        question=s.load(s.ROOT/'inputs'/f'case-{case:03}'/'question.json')['question']
        prompt=engine.renderer(s.ORIGINAL)(gold['question_type'],question,gold['answer'],engine.hypothesis(s.load(reader/'answer.json')),abstention='_abs' in gold['question_id'])
        with (target/'prompt.txt').open('x') as f:f.write(prompt)
        result=engine.execute(target,prompt,'sol-judges',case,arm)
        result.update(case=case,arm=arm,raw_label=None,effective_correct=False)
        if result['error'] is None:
            match=re.fullmatch(r'(yes|no)[.!]?',(target/'rawfinal.txt').read_text().strip().casefold())
            if match:result.update(raw_label=match[1],effective_correct=match[1]=='yes')
            else:result['error']='invalid_judge_final'
    engine.write_once(target/'receipt.json',result)
    print({'case':case,'arm':arm,'error':result['error']},flush=True)
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,required=True);p.add_argument('--end',type=int,required=True);p.add_argument('--workers',type=int,default=5);a=p.parse_args()
    engine.gate();s.JUDGE='gpt-6.1-sol';s.JUDGE_EFFORT='high'
    tasks=[(n,arm) for n in range(a.start,a.end) for arm in s.ARMS]
    with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:results=list(pool.map(grade,tasks))
    engine.write_once(s.ROOT/f'worker-sol-{a.start:03}-{a.end:03}.json',{'expected':len(tasks),'accounted':len(results),'errors':[{'case':x['case'],'arm':x['arm'],'error':x['error']} for x in results if x['error']]})

if __name__=='__main__':main()
