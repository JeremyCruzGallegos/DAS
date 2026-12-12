"""Comparación controlada; la barrera fuerza una condición de carrera."""
import sys,json,time,platform,statistics
from pathlib import Path
from threading import Barrier,Lock
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"01_Repositorio_y_Prototipo"))
from src.clinic import Clinic, Conflict

def scenario(n,safe):
    barrier=Barrier(n); accepted=[]; mutex=Lock(); clinic=Clinic();latencies=[]
    def attempt(i):
        start=time.perf_counter()
        if safe:
            barrier.wait()
            try:clinic.reserve(('admin','a1'),'p1','psi1',540,600);ok=True
            except Conflict:ok=False
        else:
            # Todas las peticiones leen la lista vacía antes de escribir.
            free=not accepted;barrier.wait();ok=free
            if ok:
                with mutex:accepted.append(i)
        elapsed=(time.perf_counter()-start)*1000
        with mutex:latencies.append(elapsed)
        return int(ok)
    with ThreadPoolExecutor(max_workers=n) as pool:count=sum(pool.map(attempt,range(n)))
    return {'requests':n,'mode':'synchronized' if safe else 'unsafe','accepted':count,'conflicts':n-count,'extra_reservations':max(0,count-1),'p95_ms':round(sorted(latencies)[max(0,int(.95*n)-1)],3)}
rows=[scenario(n,safe) for n in [2,10,20] for safe in [False,True]]
result={'scope':'Modelo Python en memoria; no valida MySQL, API, TLS ni carga productiva. Barrera deliberada para forzar la carrera.', 'python':platform.python_version(),'platform':platform.platform(),'utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'results':rows}
(Path(__file__).resolve().parents[1]/'evidence').mkdir(exist_ok=True);(Path(__file__).resolve().parents[1]/'evidence/experiment.json').write_text(json.dumps(result,indent=2,ensure_ascii=False));print(json.dumps(result,indent=2,ensure_ascii=False))
assert all(r['accepted']==1 for r in rows if r['mode']=='synchronized')
