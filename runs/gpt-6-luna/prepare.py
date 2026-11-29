"""Pin R5 source and copy case data without reading prior answers or labels."""
import argparse
import contextlib
import importlib.util
import shutil
import sys
import urllib.request
from settings import *

def master():
    assert SOURCE.name=='titan-repair-round5'
    final=load(SOURCE/'FINAL-INTEGRITY.json')
    assert final['rubric_correct']==477 and final['cases']==500
    gate=load(SOURCE/'RUN-PREFLIGHT.json');assert gate['passed'] and gate['cases']==500
    failures=[]
    for name,h in gate['frozen_sha256'].items():
        if sha(SOURCE/name)!=h:failures.append(name)
    assert not failures,failures
    manifest=load(SOURCE/'code-manifest.json')
    for name,h in manifest.items():
        assert sha(SOURCE/'code'/name)==h,name
        target=ROOT/'code'/name;target.parent.mkdir(parents=True,exist_ok=True)
        if target.exists():assert sha(target)==h
        else:shutil.copy2(SOURCE/'code'/name,target)
    target=ROOT/'harness'
    if not target.exists():shutil.copytree(SOURCE/'harness',target,ignore=shutil.ignore_patterns('__pycache__'))
    for name,h in gate['frozen_sha256'].items():
        if name.startswith('harness/'):assert sha(ROOT/name)==h,name
    tags=load_json_url('http://127.0.0.1:11434/api/tags')
    embedding={'name':'nomic-embed-text:v1.5','digest':'0a109f422b47e3a30ba2b10eca18548e944e8a23073ee3f3e947efcf3c45e59f'}
    assert any(m['name']==embedding['name'] and m['digest']==embedding['digest'] for m in tags['models'])
    for arm in ARMS:
        r=arm_root(arm);(r/'run/frozen').mkdir(parents=True,exist_ok=True)
        for name in ['code','harness']:
            p=r/name
            if not p.exists():p.symlink_to(ROOT/name,target_is_directory=True)
        shutil.copy2(SOURCE/'run/frozen/SKILL.md',r/'run/frozen/SKILL.md')
    record={'source_root':str(SOURCE),'source_round':5,'source_rubric_correct':477,'cases':500,
       'code_files_verified':len(manifest),'code_manifest_sha256':sha(SOURCE/'code-manifest.json'),
       'source_preflight_sha256':sha(SOURCE/'RUN-PREFLIGHT.json'),
       'wrapper_sha256':sha(SOURCE/'harness/newtool.py'),'skill_sha256':sha(SOURCE/'run/frozen/SKILL.md'),
       'embedding':embedding,'source_gate_members_verified':len(gate['frozen_sha256']),
       'source_preparation_sha256':sha(SOURCE/'preparation.json')}
    save(ROOT/'source-identity.json',record)
    save(ROOT/'source-code-manifest.json',manifest)
    print(record,flush=True)

def load_json_url(url):
    import json
    return json.load(urllib.request.urlopen(url,timeout=15))

def audit_module():
    spec=importlib.util.spec_from_file_location('r5_audit_stores',ROOT/'harness/audit_stores.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module

def shard(start,end):
    assert (ROOT/'source-identity.json').exists()
    prep={d['caseid']:d for d in load(SOURCE/'preparation.json')['cases']};audit=audit_module();records=[]
    for n in range(start,end):
        name=f'case-{n:03}';src=SOURCE/'run'/name;expected=prep[name];db=src/'home/out/memories/memory_store.db'
        assert sha(src/'question.json')==expected['question_sha256'],name
        assert sha(src/'histories.json')==expected['histories_sha256'],name
        with contextlib.closing(audit.connection(db)) as con:
            assert audit.logical_hash(con)==expected['logical_sha256'],name
        inp=ROOT/'inputs'/name;inp.mkdir(parents=True,exist_ok=True)
        for file in ['question.json','histories.json']:
            shutil.copy2(src/file,inp/file)
        source_raw=sha(db)
        for arm in ARMS:
            dest=case_dir(arm,n);dest.mkdir(parents=True,exist_ok=True)
            if arm!='baseline':
                if not (dest/'home').exists():shutil.copytree(src/'home',dest/'home')
                assert sha(dest/'home/out/memories/memory_store.db')==source_raw
            prompt=baseline_prompt(n) if arm=='baseline' else titan_prompt(n)
            (dest/'prompt.txt').write_text(prompt)
            shutil.copy2(src/'question.json',dest/'question.json')
            save(dest/'dispatch-claim.json',{'case':n,'arm':arm,'requested_model':MODEL,'requested_effort':EFFORT,
                 'source_round':5,'source_db_logical_sha256':expected['logical_sha256'],
                 'source_db_raw_sha256':source_raw,'source_wrapper_sha256':sha(ROOT/'harness/newtool.py')})
            save(dest/'input.json',{'question_sha256':expected['question_sha256'],'histories_sha256':expected['histories_sha256'],
                 'store_raw_sha256':source_raw if arm!='baseline' else None,
                 'store_logical_sha256':expected['logical_sha256'] if arm!='baseline' else None,
                 'prompt_sha256':sha(dest/'prompt.txt')})
        assert (case_dir('full',n)/'prompt.txt').read_bytes()==(case_dir('no_scene',n)/'prompt.txt').read_bytes()
        skill=(case_dir('full',n)/'prompt.txt').read_text().split(SKILL_MARKER,1)[1]
        assert skill.encode()==(SOURCE/'run/frozen/SKILL.md').read_bytes()
        records.append({'case':n,'source_raw_sha256':source_raw,**expected})
        print('prepared',name,flush=True)
    save(ROOT/f'preparation-{start:03}-{end:03}.json',{'start':start,'end':end,'passed':True,'cases':records})

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--master',action='store_true');p.add_argument('--start',type=int);p.add_argument('--end',type=int)
    a=p.parse_args();master() if a.master else shard(a.start,a.end)
