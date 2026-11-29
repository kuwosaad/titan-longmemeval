"""Recover only a missing reader delivery after a recorded provider failure."""
import argparse
import shutil
import time
import engine
from settings import *

def main():
    p=argparse.ArgumentParser();p.add_argument('--case',type=int,required=True);p.add_argument('--arm',choices=['baseline','no_scene','full'],required=True);a=p.parse_args()
    d=case_dir(a.arm,a.case);r=load(d/'receipt.json')
    assert r['error']=='provider_or_transport_failure'
    assert not (d/'rawfinal.txt').read_text().strip(), 'A generated final cannot be retried'
    assert any(__import__('json').loads(line).get('type')=='turn.failed' for line in (d/'events.jsonl').read_text().splitlines())
    jp=ROOT/'judges'/a.arm/f'case-{a.case:03}'
    # Wait for the stream worker to account for the original unavailable answer.
    while not (jp/'receipt.json').exists():time.sleep(1)
    j=load(jp/'receipt.json');assert j['error'].startswith('reader_') and j['raw_label'] is None
    assert not (jp/'attempt.json').exists(), 'A real judge response cannot be repeated'
    archive=ROOT/'interrupted-attempts'/a.arm/f'case-{a.case:03}'
    archive.parent.mkdir(parents=True,exist_ok=True);shutil.move(str(d),str(archive))
    ja=ROOT/'interrupted-attempts'/('judge-admin-'+a.arm)/f'case-{a.case:03}'
    ja.parent.mkdir(parents=True,exist_ok=True);shutil.move(str(jp),str(ja))
    d.mkdir(parents=True)
    for name in ['prompt.txt','question.json','input.json','dispatch-claim.json']:
        shutil.copy2(archive/name,d/name)
    if a.arm!='baseline':shutil.copytree(SOURCE/'run'/f'case-{a.case:03}'/'home',d/'home')
    engine.gate();result=engine.work('readers',(a.case,a.arm))
    if result['error']:raise RuntimeError(result['error'])
    verdict=engine.work('judges',(a.case,a.arm))
    save(ROOT/f'transport-recovery-{a.arm}-{a.case:03}.json',{'case':a.case,'arm':a.arm,
       'original_attempt':str(archive),'original_failure':r['error'],'original_final_empty':True,
       'same_prompt':sha(d/'prompt.txt')==sha(archive/'prompt.txt'),'new_reader_error':result['error'],
       'new_judge_error':verdict['error'],'strict_original_attempt_sensitivity':'count this case as zero',
       'valid_answer_repeated':False})
    if verdict['error']:raise RuntimeError(verdict['error'])

if __name__=='__main__':main()
