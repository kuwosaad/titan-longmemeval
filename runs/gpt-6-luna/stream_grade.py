"""Grade completed answers while the independent reader swarm continues."""
import argparse
import concurrent.futures
import json
import time
import engine
from ingest_baseline import ingest
from settings import *

def main():
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,required=True);p.add_argument('--end',type=int,required=True)
    p.add_argument('--workers',type=int,default=2);a=p.parse_args();engine.gate()
    remaining={(n,arm) for n in range(a.start,a.end) for arm in ARMS};running={};results=[];errors=[];stop=False
    with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
        while remaining or running:
            if not stop:
                for task in sorted(remaining):
                    if len(running)>=a.workers:break
                    n,arm=task;reader=case_dir(arm,n)/'receipt.json'
                    if not reader.exists():continue
                    r=load(reader)
                    if arm=='baseline' and r.get('error')=='invalid_reader_final':
                        if not all((case_dir(mode,n)/'receipt.json').exists() for mode in ARMS):continue
                        ingest(n,n+1)
                    remaining.remove(task);running[pool.submit(engine.work,'judges',task)]=task
            if running:
                done,_=concurrent.futures.wait(running,timeout=1,return_when=concurrent.futures.FIRST_COMPLETED)
                for future in done:
                    task=running.pop(future)
                    try:
                        result=future.result();results.append(result)
                        if result.get('startup_failure'):stop=True
                    except Exception as exc:
                        errors.append({'case':task[0],'arm':task[1],'error':str(exc)});stop=True
            else:
                if stop:break
                time.sleep(1)
            if stop and not running:break
    summary={'start':a.start,'end':a.end,'expected':3*(a.end-a.start),'accounted':len(results),'pending':len(remaining),
             'errors':[{'case':r['case'],'arm':r['arm'],'error':r['error']} for r in results if r.get('error')],
             'exceptions':errors,'stopped_dispatch':stop}
    path=ROOT/f'worker-stream-judges-{a.start:03}-{a.end:03}.json'
    if path.exists():path=path.with_name(path.stem+'-'+str(time.time_ns())+'.json')
    engine.write_once(path,summary);print(json.dumps(summary),flush=True)
    if summary['errors'] or errors or stop:raise SystemExit(1)

if __name__=='__main__':main()
