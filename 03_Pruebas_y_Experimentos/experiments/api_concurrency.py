"""Experimento sobre HTTP real y transacciones SQLite del prototipo."""
import sys,tempfile,threading,json,time,urllib.request,urllib.error,http.cookiejar,platform
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from http.server import ThreadingHTTPServer
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"01_Repositorio_y_Prototipo"));import app

def run():
 with tempfile.TemporaryDirectory() as tmp:
  app.DB=Path(tmp)/'experiment.db';app.init_db();server=app.Server(('127.0.0.1',0),app.Handler);threading.Thread(target=server.serve_forever,daemon=True).start();url='http://127.0.0.1:'+str(server.server_port)
  client=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
  req=urllib.request.Request(url+'/api/login',json.dumps({'email':'admin@demo.test','password':'AdminDemo123!'}).encode(),{'Content-Type':'application/json'})
  with client.open(req):pass
  cookie='; '.join(c.name+'='+c.value for c in client.handlers[-1].cookiejar) if False else None
  # Copiar cookie desde el jar del handler, una conexión independiente por solicitud.
  handler=next(h for h in client.handlers if isinstance(h,urllib.request.HTTPCookieProcessor));cookie='; '.join(c.name+'='+c.value for c in handler.cookiejar)
  rows=[]
  for n in [2,10,20]:
   with app.connect() as c:c.execute('DELETE FROM appointments')
   barrier=threading.Barrier(n)
   def attempt(_):
    payload=json.dumps({'patient_id':1,'psychologist_id':2,'start':'2026-12-14T09:00','end':'2026-12-14T09:45'}).encode();barrier.wait();t=time.perf_counter();req=urllib.request.Request(url+'/api/appointments',payload,{'Content-Type':'application/json','Cookie':cookie})
    try:
     with urllib.request.urlopen(req,timeout=10) as response:code=response.status
    except urllib.error.HTTPError as e:code=e.code;e.close()
    return code,(time.perf_counter()-t)*1000
   with ThreadPoolExecutor(max_workers=n) as pool:results=list(pool.map(attempt,range(n)))
   with app.connect() as c:stored=c.execute('SELECT count(*) FROM appointments').fetchone()[0]
   times=sorted(t for _,t in results);row={'requests':n,'created_201':sum(s==201 for s,_ in results),'conflict_409':sum(s==409 for s,_ in results),'other':sum(s not in (201,409) for s,_ in results),'stored':stored,'p95_ms':round(times[max(0,int(.95*n)-1)],2)};rows.append(row)
   assert row['created_201']==1 and row['conflict_409']==n-1 and stored==1,row
  server.shutdown();server.server_close()
  data={'utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'environment':platform.platform(),'python':platform.python_version(),'scope':'HTTP local + SQLite BEGIN IMMEDIATE. No demuestra comportamiento de MySQL ni capacidad productiva.','results':rows};(Path(__file__).resolve().parents[1]/'evidence/api_experiment.json').write_text(json.dumps(data,indent=2,ensure_ascii=False));print(json.dumps(data,indent=2,ensure_ascii=False))
if __name__=='__main__':run()
