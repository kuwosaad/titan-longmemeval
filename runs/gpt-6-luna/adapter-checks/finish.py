import json, subprocess, sys, os, hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1]; D=R/'adapter-checks'; T=D/'clones'; env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def cli(*args):
 p=subprocess.run([sys.executable,str(R/'harness/newtool.py'),'--root',str(T/'cli/arms/full'),'--case','0',*args],capture_output=True,text=True,check=True,env=env);return p.stdout
class MCP:
 def __init__(self,arm):
  code=f'import sys; from pathlib import Path; sys.path.insert(0,{str(R)!r}); import settings; settings.ROOT=Path({str(T/"mcp")!r}); import mcp_server; mcp_server.serve(0,{arm!r})'
  self.p=subprocess.Popen([sys.executable,'-c',code],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=env);self.i=0
 def call(self,method,params={}):
  self.i+=1;self.p.stdin.write(json.dumps({'jsonrpc':'2.0','id':self.i,'method':method,'params':params})+'\n');self.p.stdin.flush();line=self.p.stdout.readline()
  if not line: raise RuntimeError('MCP exited: '+self.p.stderr.read())
  return json.loads(line)['result']
 def tool(self,name,args={}):return self.call('tools/call',{'name':name,'arguments':args})
 def close(self):self.p.stdin.close();self.p.wait();return self.p.stderr.read()
def txt(v): return v['content'][0]['text']
search=(D/'cli-search.json').read_text(); ms=(D/'mcp-search.json').read_text(); q=json.loads(search);sceneid=q['scene_refs'][0]['scene_id']
full=MCP('full'); fl=full.call('tools/list'); mi=full.tool('instructions'); scene_cli=cli('scene',sceneid,'--neighbors','1'); scene_mcp=full.tool('scene',{'scene_id':sceneid,'neighbors':1}); full.close()
no=MCP('no_scene'); nl=no.call('tools/list'); ni=no.tool('instructions'); blocked=no.tool('scene',{'scene_id':sceneid,'neighbors':1}); no.close()
(D/'cli-scene.json').write_text(scene_cli);(D/'mcp-scene.json').write_text(txt(scene_mcp)); sc=json.loads(scene_cli)
fp=(T/'cli/arms/full/run/case-000/prompt.txt').read_bytes(); np=(T/'mcp/arms/no_scene/run/case-000/prompt.txt').read_bytes(); skill=(R/'arms/full/run/frozen/SKILL.md').read_bytes(); marker=b'Full unedited Titan memory workflow skill follows:\n'
original=Path('<workspace>/titan-repair-round5/newtool.py')
if not original.exists(): original=Path('<workspace>/titan-repair-round5/harness/newtool.py')
checks={'instructions_byte_equal':(D/'instructions-equality.json').read_text() and json.loads((D/'instructions-equality.json').read_text())['equal'], 'search_byte_equal':search==ms,'search_json_equal':json.loads(search)==json.loads(ms),'scene_byte_equal':scene_cli==txt(scene_mcp),'scene_json_equal':sc==json.loads(txt(scene_mcp)),'scene_source_passage_preserved':bool(sc.get('anchor',{}).get('text')) and sc['anchor']['text']==json.loads(txt(scene_mcp))['anchor']['text'],'neighbor_navigation_equal':bool(sc.get('neighbors')) and sc['neighbors']==json.loads(txt(scene_mcp))['neighbors'],'full_scene_listed':'scene' in [t['name'] for t in fl['tools']],'no_scene_excluded':'scene' not in [t['name'] for t in nl['tools']],'injected_scene_blocked':blocked.get('isError') is True and 'unavailable' in txt(blocked),'arm_prompts_identical':fp==np,'skill_exact':marker in fp and fp.split(marker,1)[1]==skill,'mcp_instructions_match_prompt':txt(mi).encode()==fp and txt(ni).encode()==np,'search_has_source_passages':bool(q.get('scenes') or q.get('scene_brief')),'original_wrapper_matches_copy':original.exists() and sha(original)==sha(R/'harness/newtool.py')}
result={'passed':all(v for k,v in checks.items() if k!='search_has_source_passages'), 'checks':checks,'original_wrapper_path':str(original),'original_wrapper_sha256':sha(original) if original.exists() else None,'copied_wrapper_sha256':sha(R/'harness/newtool.py'),'query':'graduation degree','search_options':'default detail=full','scene_id':sceneid,'scene_options':{'neighbors':1},'scene_neighbor_count':len(sc.get('neighbors',[])),'no_model_calls':True,'note':'Search returned no native source passages (scenes and scene_brief empty); exact source-passage preservation checked on opened scene. No source payload was rewritten.'}
(R/'adapter-parity.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
