import json, shutil, subprocess, sys, os, hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1]; D=R/'adapter-checks'; T=D/'clones'
for transport in ('cli','mcp'):
 for arm in ('full','no_scene'):
  root=T/transport/'arms'/arm; target=root/'run/case-000'; target.mkdir(parents=True,exist_ok=True)
  src=R/'arms'/arm/'run/case-000'
  shutil.copytree(src/'home',target/'home')
  for name in ('prompt.txt','dispatch-claim.json'): shutil.copy2(src/name,target/name)
  (root/'run/frozen').mkdir(parents=True,exist_ok=True); shutil.copy2(R/'arms'/arm/'run/frozen/SKILL.md',root/'run/frozen/SKILL.md')
  for name in ('code','harness'): (root/name).symlink_to(R/name,target_is_directory=True)
def cli(*args):
 root=T/'cli/arms/full'; p=subprocess.run([sys.executable,str(R/'harness/newtool.py'),'--root',str(root),'--case','0',*args],capture_output=True,text=True,check=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'}); return p.stdout
class MCP:
 def __init__(self,arm):
  code=f'import sys; from pathlib import Path; sys.path.insert(0,{str(R)!r}); import settings; settings.ROOT=Path({str(T/"mcp")!r}); import mcp_server; mcp_server.serve(0,{arm!r})'
  self.p=subprocess.Popen([sys.executable,'-c',code],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'});self.i=0
 def call(self,method,params={}):
  self.i+=1; self.p.stdin.write(json.dumps({'jsonrpc':'2.0','id':self.i,'method':method,'params':params})+'\n');self.p.stdin.flush(); line=self.p.stdout.readline();
  if not line: raise RuntimeError('MCP exited: '+self.p.stderr.read())
  return json.loads(line)['result']
 def tool(self,name,args={}): return self.call('tools/call',{'name':name,'arguments':args})
 def close(self): self.p.stdin.close();self.p.wait();return self.p.stderr.read()
def txt(v): return v['content'][0]['text']
c=cli('instructions'); m=MCP('full'); mi=m.tool('instructions'); cs=cli('search','graduation degree'); ms=m.tool('search',{'query':'graduation degree'}); (D/'cli-search.json').write_text(cs); (D/'mcp-search.json').write_text(txt(ms)); (D/'instructions-equality.json').write_text(json.dumps({'equal':c==txt(mi)})); m.close()
print('search_equal',cs==txt(ms));print('search_sample',cs[:4000])
