"""Fail closed on source/version, case, prompt, transport, and store identities."""
from settings import *

def main():
    identity=load(ROOT/'source-identity.json')
    assert identity['source_root']==str(SOURCE) and identity['source_round']==5 and identity['source_rubric_correct']==477
    assert SOURCE.name=='titan-repair-round5'
    manifest=load(ROOT/'source-code-manifest.json')
    assert len(manifest)==459
    for name,h in manifest.items():assert sha(ROOT/'code'/name)==h==sha(SOURCE/'code'/name),name
    for name in ['harness/newtool.py','run/frozen/SKILL.md']:
        expected=load(SOURCE/'RUN-PREFLIGHT.json')['frozen_sha256'][name]
        if name.startswith('harness'):assert sha(ROOT/name)==expected
        else:
            for arm in ARMS:assert sha(arm_root(arm)/name)==expected
    records=[]
    for start in range(0,500,50):
        d=load(ROOT/f'preparation-{start:03}-{start+50:03}.json');assert d['passed'];records.extend(d['cases'])
    assert len(records)==500 and {r['case'] for r in records}==set(range(500))
    for row in records:
        n=row['case']
        assert (case_dir('full',n)/'prompt.txt').read_bytes()==(case_dir('no_scene',n)/'prompt.txt').read_bytes()
        for arm in ARMS:
            d=case_dir(arm,n);inp=load(d/'input.json')
            assert sha(d/'prompt.txt')==inp['prompt_sha256']
            assert sha(d/'question.json')==row['question_sha256']
            if arm!='baseline':assert sha(d/'home/out/memories/memory_store.db')==row['source_raw_sha256']
        assert sha(ROOT/'inputs'/f'case-{n:03}'/'histories.json')==row['histories_sha256']
    parity=load(ROOT/'adapter-parity.json');assert parity['passed'] and parity['no_model_calls']
    review=load(ROOT/'independent-source-review.json')
    assert review.get('passed') is True,review
    contract={'source_round':5,'source_root':str(SOURCE),'original_rubric_score':477,'cases':500,
       'reader_model':MODEL,'reader_effort':EFFORT,'judge_model':JUDGE,'judge_effort':JUDGE_EFFORT,
       'conditions':{'baseline':'all original histories, no Titan','no_scene':'unchanged R5 search/recent including native source passages; scene tool disabled',
                     'full':'unchanged R5 search/recent/scene including neighbor navigation'},
       'paired_titan_prompts_byte_identical':True,'r5_skill_verbatim':True,'r5_wrapper_unmodified':True,
       'interface':'MCP delegates unchanged original R5 run_action; command-to-tool transport note is identical in both Titan modes',
       'all_fresh_readers':True,'all_fresh_judges':True,'no_answer_quality_reruns':True,
       'reader_output_parser':'unmodified frozen R5 harness.reader.parse_final',
       'judge_prompt':'unmodified frozen R5 harness.evaluate.renderer and hypothesis',
       'judge_label_format':'whole yes/no case-insensitive with optional single terminal period or exclamation',
       'reader_seconds_limit':1200,'judge_seconds_limit':600,'source_identity':identity}
    save(ROOT/'contract.json',contract)
    names=['settings.py','engine.py','mcp_server.py','source-identity.json','source-code-manifest.json','contract.json','adapter-parity.json','independent-source-review.json']
    names+=['code/'+name for name in manifest]
    names+=['harness/'+p.name for p in (ROOT/'harness').glob('*.py')]
    names += [f'arms/{arm}/run/frozen/SKILL.md' for arm in ARMS]
    frozen={name:sha(ROOT/name) for name in names}
    save(ROOT/'PREFLIGHT.json',{'passed':True,'cases':500,'source_round':5,'source_rubric_correct':477,
       'paired_titan_prompts':500,'matching_store_pairs':500,'source_code_files':459,
       'frozen_sha256':frozen})
    print('PASS: Round5, 477/500 source; 459 code files; 500 identical store/prompt pairs; original wrapper parity; independent review.')

if __name__=='__main__':main()
