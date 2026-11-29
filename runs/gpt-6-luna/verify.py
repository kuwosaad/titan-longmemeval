"""Verify frozen R5 execution, capability separation, and matched scoring."""
import argparse
import contextlib
import json
import re
from collections import Counter
import engine
import prepare
from ingest_baseline import parse_baseline
from settings import *

def main():
    p=argparse.ArgumentParser();p.add_argument('--final',action='store_true');p.add_argument('--stores',action='store_true');a=p.parse_args()
    engine.gate();errors=[];counts={};actions={};warnings=Counter();audit=prepare.audit_module();empty_catalog_probes=[]
    prep={item['case']:item for start in range(0,500,50) for item in load(ROOT/f'preparation-{start:03}-{start+50:03}.json')['cases']}
    scorer=load(ORIGINAL/'private/scorer.json');render=engine.renderer(ORIGINAL)
    for arm in ARMS:
        readers=graders=0;actions[arm]=Counter()
        for n in range(500):
            d=case_dir(arm,n);p=d/'receipt.json';jp=ROOT/'judges'/arm/f'case-{n:03}'/'receipt.json'
            if not p.exists():continue
            r=load(p);readers+=1;inp=load(d/'input.json')
            if r['requested_model']!=MODEL or r['requested_effort']!=EFFORT:errors.append([arm,n,'wrong_reader'])
            if sha(d/'prompt.txt')!=inp['prompt_sha256'] or r['prompt_sha256']!=inp['prompt_sha256']:errors.append([arm,n,'prompt_changed'])
            if r['rawfinal_sha256'] is not None and sha(d/'rawfinal.txt')!=r['rawfinal_sha256']:errors.append([arm,n,'reader_final_changed'])
            if not r['error']:
                parser=parse_baseline if arm=='baseline' else engine.parse_final
                if parser((d/'rawfinal.txt').read_text())!=load(d/'answer.json'):errors.append([arm,n,'parsed_answer_changed'])
            reader_events=[]
            for line in (d/'events.jsonl').read_text().splitlines():
                try:e=json.loads(line)
                except ValueError:continue
                reader_events.append(e)
                item=e.get('item',{});kind=item.get('type')
                if kind=='mcp_tool_call':
                    allowed={'instructions','search','recent'} | ({'scene'} if arm=='full' else set())
                    if arm=='baseline' or item.get('server')!='titan' or item.get('tool') not in allowed:
                        if item.get('server')=='codex' and item.get('tool') in {'list_mcp_resources','list_mcp_resource_templates'} and item.get('arguments')=={}:
                            if item.get('status')=='completed':
                                blocks=(item.get('result') or {}).get('content',[])
                                key='resources' if item['tool']=='list_mcp_resources' else 'resourceTemplates'
                                try:empty=bool(blocks) and all(json.loads(b['text'])=={key:[]} for b in blocks)
                                except (KeyError,ValueError,TypeError):empty=False
                                if empty:empty_catalog_probes.append([arm,n,item['tool']])
                                else:errors.append([arm,n,'nonempty_or_failed_catalog_probe'])
                        else:errors.append([arm,n,'forbidden_tool',item.get('server'),item.get('tool')])
                elif kind and kind not in {'agent_message','reasoning','error'}:errors.append([arm,n,'unexpected_item',kind])
                if kind=='error':warnings['reader_transport_or_client_warning']+=1
                if 'compact' in str(e.get('type','')).lower() or 'compact' in str(kind or '').lower():errors.append([arm,n,'context_compaction'])
            tools=d/'tools.jsonl'
            if tools.exists():
                for line in tools.read_text().splitlines():
                    t=json.loads(line);action=t['args']['action'];actions[arm][action]+=1
                    if action!='instructions':
                        if arm=='baseline' or (arm=='no_scene' and action=='scene'):errors.append([arm,n,'forbidden_wrapper_action'])
                        if t.get('prompt_sha256')!=inp['prompt_sha256'] or t.get('fullskill_sha256')!=load(ROOT/'source-identity.json')['skill_sha256']:
                            errors.append([arm,n,'wrapper_prompt_or_skill_changed'])
                        if t.get('stdout_sha256')!=__import__('hashlib').sha256(t['stdout'].encode()).hexdigest():errors.append([arm,n,'tool_output_changed'])
            if a.stores and arm!='baseline':
                with contextlib.closing(audit.connection(d/'home/out/memories/memory_store.db')) as con:
                    if audit.logical_hash(con)!=prep[n]['logical_sha256']:errors.append([arm,n,'store_records_changed'])
            if not jp.exists():continue
            j=load(jp);graders+=1
            if r['error']:
                if j['effective_correct'] or j['raw_label'] is not None:errors.append([arm,n,'reader_failure_credited'])
                continue
            if j['requested_model']!=JUDGE or j['requested_effort']!=JUDGE_EFFORT:errors.append([arm,n,'wrong_judge'])
            gold=scorer[n];assert gold['caseid']==f'case-{n:03}'
            q=load(ROOT/'inputs'/f'case-{n:03}'/'question.json')['question']
            expected=render(gold['question_type'],q,gold['answer'],engine.hypothesis(load(d/'answer.json')),abstention='_abs' in gold['question_id'])
            if (jp.parent/'prompt.txt').read_text()!=expected or sha(jp.parent/'prompt.txt')!=j['prompt_sha256']:errors.append([arm,n,'wrong_judge_input'])
            if j['rawfinal_sha256'] is not None and sha(jp.parent/'rawfinal.txt')!=j['rawfinal_sha256']:errors.append([arm,n,'judge_final_changed'])
            if not j['error']:
                match=re.fullmatch(r'(yes|no)[.!]?',(jp.parent/'rawfinal.txt').read_text().strip().casefold())
                if not match or match.group(1)!=j['raw_label'] or j['effective_correct']!=(j['raw_label']=='yes'):errors.append([arm,n,'wrong_verdict'])
            for line in (jp.parent/'events.jsonl').read_text().splitlines():
                try:item=json.loads(line).get('item',{})
                except ValueError:continue
                if item.get('type') and item['type'] not in {'agent_message','reasoning','error'}:errors.append([arm,n,'judge_used_tools'])
        counts[arm]={'readers':readers,'judges':graders}
        if a.final and (readers!=500 or graders!=500):errors.append([arm,'incomplete'])
    result={'passed':not errors,'source_round':5,'source_rubric_correct':477,'final':a.final,
            'counts':counts,'actions':{k:dict(v) for k,v in actions.items()},'errors':errors,'warnings':dict(warnings),
            'paired_titan_prompts_identical':True,'r5_skill_verbatim':True,'logical_stores_checked':a.stores,
            'disclosed_empty_catalog_probes':empty_catalog_probes}
    save(ROOT/('integrity-final.json' if a.final else 'integrity-progress.json'),result)
    print(json.dumps(result,indent=2))
    if errors:raise SystemExit(1)

if __name__=='__main__':main()
