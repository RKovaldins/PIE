"""Run actual installed PIE manuscript/research operations; resumable by witness."""
import hashlib, importlib.util, json, os, queue, subprocess, sys, threading, time
from pathlib import Path
HERE=Path(__file__).resolve().parent
V2=HERE.parents[3]
BUNDLE=Path('C:/Users/Administrator/.codex/plugins/cache/personal/pie-host-runtime/0.1.0+codex.20260928180854')
ENGINE='pie-engine::88a88d2917875cbbb4fb4937'
SCOPE='multifaceted_holonomy_manuscript_20261031'
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bind(p):return {'path':str(Path(p).resolve()),'sha256':sha(p)}
def write(n,v):(HERE/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def unpack(raw):
    if raw.get('structuredContent'):return raw['structuredContent']
    t=next(c['text'] for c in raw['content'] if c['type']=='text')
    try:return json.loads(t)
    except ValueError:raise RuntimeError(t)
class Client:
    def __init__(self):
        c=read(BUNDLE/'runtime.local.json');self.q=queue.Queue();self.index=0
        env={**os.environ,'PLUGIN_ROOT':str(BUNDLE),'PIE_ASSISTANT_HOST':c['backend_host'],'PIE_ASSISTANT_PORT':str(c['backend_port']),'PIE_REPOSITORY_ROOT':c['repository_root'],'PIE_RUNTIME_PYTHON':c['python'],'PIE_HOST_XI_ROOT':'C:/Users/Administrator/.codex/plugins/data/pie-host-runtime-personal/backend/plugin-host-runtime','PYTHONUTF8':'1','PYTHONIOENCODING':'utf-8','PYTHONDONTWRITEBYTECODE':'1'}
        self.err=(HERE/'native_stderr.log').open('a',encoding='utf-8')
        self.p=subprocess.Popen([c['python'],'-B',str(BUNDLE/'mcp_proxy/pie_mcp_proxy_v0_1.py')],cwd=BUNDLE,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=self.err,text=True,encoding='utf-8',creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        def consume():
            for line in self.p.stdout:
                try:self.q.put(json.loads(line))
                except ValueError:pass
        threading.Thread(target=consume,daemon=True).start()
        self.call('initialize',{'protocolVersion':'2025-06-18','capabilities':{},'clientInfo':{'name':'holonomy-manuscript','version':'0.1'}})
        self.p.stdin.write(json.dumps({'jsonrpc':'2.0','method':'notifications/initialized','params':{}})+'\n');self.p.stdin.flush()
    def call(self,method,params):
        self.index+=1;end=time.monotonic()+220
        self.p.stdin.write(json.dumps({'jsonrpc':'2.0','id':self.index,'method':method,'params':params})+'\n');self.p.stdin.flush()
        while True:
            r=self.q.get(timeout=max(.1,end-time.monotonic()))
            if r.get('id')==self.index:
                if 'error' in r:raise RuntimeError(r['error'])
                return r['result']
    def tool(self,n,a):return unpack(self.call('tools/call',{'name':n,'arguments':a}))
    def invoke(self,op,schema,values,label,stage='expand'):
        existing=HERE/(label+'_WITNESS.json')
        if existing.is_file() and (HERE/(label+'_CLOSURE.json')).is_file():
            r=read(HERE/(label+'_RETURN.json'));w=r['routed_action']['actual_consequence']['execution_witness']
            old=read(HERE/(label+'_ROUTE.json'))['next_action']['arguments']['context']['intake']
            if old=={'schema_id':schema,'values':values} and sha(existing)==w['sha256'] and sha(w['path'])==w['sha256'] and read(HERE/(label+'_CLOSURE.json')).get('outcome')=='CLOSE_CURRENT':
                print(json.dumps({'reused':label}),flush=True);return read(existing)['actual_results']
        input_digest=hashlib.sha256(json.dumps(values,sort_keys=True).encode()).hexdigest()[:16]
        context={'intake':{'schema_id':schema,'values':values},'engine_work':{'engine_identity':ENGINE,'stage':stage,'work_identity':'manuscript-'+label+'::'+input_digest,'operation':op}}
        r=self.tool('pie_route_task',{'question':op,'scope':SCOPE,'context':context});write(label+'_ROUTE.json',r)
        a=r['next_action']['arguments'];a['context']['execution_authorized']=True
        r=self.tool('pie_execute_contract',a);write(label+'_RETURN.json',r)
        c=r['routed_action']['actual_consequence'];w=c['execution_witness'];assert sha(w['path'])==w['sha256']
        existing.write_bytes(Path(w['path']).read_bytes())
        close=self.tool('pie_return_result',{'active_cell_identity':r['current_scope']['active_cell_identity'],'files_changed':[],'result':c,'unexpected_residue':[]});write(label+'_CLOSURE.json',close)
        assert c['passed'] and close.get('outcome')=='CLOSE_CURRENT',(c,close)
        print(json.dumps({'label':label,'passed':c['passed'],'statuses':[x.get('status') for x in read(existing)['actual_results']]}),flush=True)
        return read(existing)['actual_results']
    def close(self):
        self.p.stdin.close()
        try:self.p.wait(timeout=6)
        except subprocess.TimeoutExpired:self.p.terminate();self.p.wait(timeout=6)
        self.err.close()
def main():
    c=Client()
    try:
        if sys.argv[1]=='controls':
            outputs={}
            for n in ['commutator','conjugate','pure_gauge']:
                outputs[n]=c.invoke('ReadoutTransport','pie.intake.readouttransport',{'case_source':bind(HERE/'cases'/(n+'.json'))},n)[0]
            write('NATIVE_CONTROL_RESULTS.json',outputs)
        elif sys.argv[1]=='prepare':
            o=c.invoke('PrepareManuscript','pie.intake.preparemanuscript',{'case_source':bind(HERE/'MANUSCRIPT_CASE.json')},'prepare')[0];write('PREPARED.json',o)
        elif sys.argv[1]=='compile':
            o=c.invoke('CompileManuscript','pie.intake.compilemanuscript',{'input_source':read(HERE/'PREPARED.json')['input_source'],'draft_source':bind(HERE/'manuscript.tex')},'compile')[0];write('COMPILED.json',o)
            assert o['pdf_compiled'],o
            (HERE/'manuscript.pdf').write_bytes(Path(o['pdf_source']['path']).read_bytes())
            (HERE/'BUILD.json').write_bytes(Path(o['build_source']['path']).read_bytes())
    finally:c.close()
if __name__=='__main__':main()
