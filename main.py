import os,sys,json,time,webbrowser,secrets,threading
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
os.environ['OMP_NUM_THREADS']='1'
models={}
def run(n,t):
 import numpy as np, onnxruntime as ort, tokenizers
 if n not in models:
  op=ort.SessionOptions();op.intra_op_num_threads=5;op.inter_op_num_threads=1
  op.enable_cpu_mem_arena=False
  tok=tokenizers.Tokenizer.from_file(n+'.json')
  tok.no_padding();tok.enable_truncation(max_length={'multi':384,'gpt':192,'bert':512,'embed':256}[n])
  models[n]=(tok,ort.InferenceSession(n+'.onnx',op,providers=['CPUExecutionProvider']))
 tok,s=models[n];x=np.array([tok.encode(t).ids],dtype=np.int64)
 inputs={i.name:(x if i.name=='input_ids' else np.empty((1,12,0,64),dtype=np.float32) if 'past_key' in i.name else np.zeros_like(x) if i.name=='token_type_ids' else np.arange(x.shape[1],dtype=np.int64)[None,:] if i.name=='position_ids' else np.ones_like(x)) for i in s.get_inputs()}
 y=s.run([s.get_outputs()[0].name],inputs)[0][0]
 if n=='multi':return float(y.item())
 if n=='bert':return float(y[1]-y[0])
 if n=='embed':
  u=y.mean(0);return u/max(1e-8,np.linalg.norm(u))
 if len(x[0])<2:return 0
 z=y[:-1];z-=z.max(1,keepdims=True)
 return float(np.log(np.exp(z).sum(1)).mean()-z[np.arange(len(z)),x[0,1:]].mean())
def analyze(req):
 lang,t=req
 multi=run("multi",t)
 if lang=="tr":return [None,None,[],multi]
 return [run('bert',t),run('gpt',t),run('embed',t).tolist(),multi]
if __name__=='__main__':
 token='/'+secrets.token_urlsafe(24)
 last=time.monotonic()
 lock=threading.Lock()
 class Handler(BaseHTTPRequestHandler):
  def log_message(self,*args):pass
  def reply(self,data,typ='application/json'):
   self.send_response(200);self.send_header('Content-Type',typ);self.send_header('Cache-Control','no-store');self.send_header('X-Frame-Options','DENY');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
  def do_GET(self):
   global last
   if self.path!=token or self.headers.get('Host')!=host:return self.send_error(404)
   last=time.monotonic();self.reply(Path('index.html').read_bytes(),'text/html; charset=utf-8')
  def do_POST(self):
   global last
   if self.path!=token or self.headers.get('Origin')!='http://'+host or self.headers.get('Host')!=host or self.headers.get('Content-Type')!='application/json':return self.send_error(403)
   size=int(self.headers.get('Content-Length','0'))
   if not 0<size<100000:return self.send_error(400)
   last=time.monotonic()
   try:
    req=json.loads(self.rfile.read(size))
    with lock:out=analyze(req) if req else []
    self.reply(json.dumps(out,allow_nan=False).encode())
   except Exception as e:self.reply(json.dumps({'error':str(e)[:240]}).encode())
 srv=ThreadingHTTPServer(('127.0.0.1',0),Handler);srv.timeout=2
 host='127.0.0.1:'+str(srv.server_port);url='http://'+host+token
 if '--test' in sys.argv:print(url,flush=True)
 else:webbrowser.open(url)
 while time.monotonic()-last<240:srv.handle_request()

