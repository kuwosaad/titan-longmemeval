import json, shutil, subprocess, sys, os
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'adapter-checks';T=D/'passage-clones';env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'}
def setup(transport,arm,n):
 root=T/str(n)/transport/'arms'/arm;dst=root/f'run/case-{n:03}';src=R/'arms'/arm/f'run/case-{n:03}';dst.mkdir(parents=True);shutil.copytree(src/'home',dst/'home')
 for name in ('prompt.txt','dispatch-claim.json'):shutil.copy2(src/name,dst/name)
 (root/'run/frozen').mkdir();shutil.copy2(R/'arms'/arm/'run/frozen/SKILL.md',root/'run/frozen/SKILL.md')
 for name in ('code','harness'):(root/name).symlink_to(R/name,target_is_directory=True)
 return root
def cli(root,n,*args):return subprocess.run([sys.executable,str(R/'harness/newtool.py'),'--root',str(root),'--case',str(n),*args],capture_output=True,text=True,check=True,env=env).stdout
class MCP:
 def __init__(self,root,n,arm):
  code=f'import sys; from pathlib import Path; sys.path.insert(0,{str(R)!r}); import settings; settings.ROOT=Path({str(root)!r}); import mcp_server; mcp_server.serve({n},{arm!r})';self.p=subprocess.Popen([sys.executable,'-c',code],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=env);self.i=0
 def tool(self,name,args={}):
  self.i+=1;self.p.stdin.write(json.dumps({'jsonrpc':'2.0','id':self.i,'method':'tools/call','params':{'name':name,'arguments':args}})+'\n');self.p.stdin.flush(); line=self.p.stdout.readline()
  if not line:raise RuntimeError(self.p.stderr.read())
  res=json.loads(line)['result'];assert not res['isError'],res;return res['content'][0]['text']
 def close(self):self.p.stdin.close();self.p.wait()
results=[]
for n,query in [(0,'Business Administration'),(14,'clothing brand first purchase discount')]:
 armresults={}
 for arm in ('full','no_scene'):
  cr=setup('cli',arm,n);setup('mcp',arm,n);cli(cr,n,'instructions');m=MCP(T/str(n)/'mcp',n,arm);m.tool('instructions');a=cli(cr,n,'search',query);b=m.tool('search',{'query':query});m.close();obj=json.loads(a);passages=[x for x in obj.get('memories',[]) if x.get('result_kind')=='source_passage'];(D/f'passage-{n:03}-{arm}-cli.json').write_text(a);(D/f'passage-{n:03}-{arm}-mcp.json').write_text(b)
  armresults[arm]={'byte_equal':a==b,'json_equal':obj==json.loads(b),'source_passage_count':len(passages),'brief_equal':obj.get('brief')==json.loads(b).get('brief'),'brief_contains_passage':any(p.get('text') and p['text'] in obj.get('brief','') for p in passages)}
 results.append({'case':n,'query':query,'arms':armresults,'arms_byte_equal':(D/f'passage-{n:03}-full-cli.json').read_bytes()==(D/f'passage-{n:03}-no_scene-cli.json').read_bytes()})
print(json.dumps(results,indent=2));(D/'passage-results.json').write_text(json.dumps(results,indent=2)+'\n')
