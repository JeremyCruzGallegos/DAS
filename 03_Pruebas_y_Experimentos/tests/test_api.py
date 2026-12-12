import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"01_Repositorio_y_Prototipo"))
import unittest,tempfile,threading,json,sqlite3,urllib.request,urllib.error,http.cookiejar,os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from http.server import ThreadingHTTPServer
import app
class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory();app.DB=Path(cls.tmp.name)/'api.db';app.init_db();cls.server=app.Server(('127.0.0.1',0),app.Handler);cls.base='http://127.0.0.1:'+str(cls.server.server_port);cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
    @classmethod
    def tearDownClass(cls):cls.server.shutdown();cls.server.server_close();cls.tmp.cleanup()
    def setUp(self):
        with app.connect() as c:
            for t in ['audit','revisions','sessions','appointments']:c.execute('DELETE FROM '+t)
            c.execute("DELETE FROM assigned WHERE patient_id>2");c.execute('DELETE FROM patients WHERE id>2');c.execute("UPDATE schedules SET start='08:00',end='18:00'")
        self.admin=self.login('admin','AdminDemo123!');self.psi=self.login('psicologo','PsicoDemo123!');self.patient=self.login('paciente','PacienteDemo123!')
    def client(self):return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    def call(self,client,path,method='GET',data=None):
        req=urllib.request.Request(self.base+'/api/'+path,data=json.dumps(data).encode() if data is not None else None,headers={'Content-Type':'application/json'},method=method)
        try:
            with client.open(req) as r:return r.status,json.load(r)
        except urllib.error.HTTPError as e:return e.code,json.load(e)
    def login(self,name,password):
        c=self.client();status,_=self.call(c,'login','POST',{'email':name+'@demo.test','password':password});self.assertEqual(status,200);return c
    def reserve(self,client=None,**kw):return self.call(client or self.admin,'appointments','POST',dict(patient_id=1,psychologist_id=2,start='2026-12-14T09:00',end='2026-12-14T09:45',**kw))
    def test_api_00_health(self):self.assertEqual(self.call(self.client(),'health'),(200,{'status':'ok'}))
    def test_api_01_login_required(self):self.assertEqual(self.call(self.client(),'patients')[0],401)
    def test_api_02_bad_login(self):self.assertEqual(self.call(self.client(),'login','POST',{'email':'admin@demo.test','password':'wrong'})[0],401)
    def test_api_03_patient_creation(self):
        s,d=self.call(self.admin,'patients','POST',{'name':'Prueba','document':'TEST-1','psychologist_id':2});self.assertEqual(s,201);self.assertGreater(d['id'],2)
    def test_api_04_duplicate_patient(self):self.assertEqual(self.call(self.admin,'patients','POST',{'name':'Prueba','document':'DEMO-001'})[0],409)
    def test_api_05_patient_cannot_create(self):self.assertEqual(self.call(self.patient,'patients','POST',{'name':'Prueba','document':'TEST-X'})[0],403)
    def test_api_06_create_persist(self):
        self.assertEqual(self.reserve()[0],201)
        with app.connect() as c:self.assertEqual(c.execute('SELECT count(*) FROM appointments').fetchone()[0],1)
    def test_api_07_overlap(self):self.reserve();self.assertEqual(self.reserve()[0],409)
    def test_api_08_adjacent(self):
        self.reserve();s,_=self.call(self.admin,'appointments','POST',{'patient_id':1,'psychologist_id':2,'start':'2026-12-14T09:45','end':'2026-12-14T10:30'});self.assertEqual(s,201)
    def test_api_09_invalid_time(self):
        self.assertEqual(self.call(self.admin,'appointments','POST',{'patient_id':1,'psychologist_id':2,'start':'2026-12-14T12:00','end':'2026-12-14T11:00'})[0],400)
    def test_api_10_patient_scope(self):
        self.assertEqual(self.call(self.patient,'appointments','POST',{'patient_id':2,'psychologist_id':2,'start':'2026-12-14T09:00','end':'2026-12-14T10:00'})[0],403)
    def test_api_11_concurrent_20(self):
        with ThreadPoolExecutor(max_workers=20) as p:statuses=list(p.map(lambda _:self.reserve()[0],range(20)))
        self.assertEqual(statuses.count(201),1);self.assertEqual(statuses.count(409),19)
    def test_api_12_admin_no_history(self):self.assertEqual(self.call(self.admin,'history/1')[0],403)
    def test_api_13_patient_no_history(self):self.assertEqual(self.call(self.patient,'history/1')[0],403)
    def test_api_14_clinical_revision(self):
        s,d=self.call(self.psi,'sessions','POST',{'patient_id':1,'content':'Original'});self.assertEqual(s,201);sid=d['id']
        self.assertEqual(self.call(self.psi,'sessions/'+str(sid),'PATCH',{'version':1,'content':'Corregido','reason':'Precisión'})[0],200)
        s,h=self.call(self.psi,'history/1');self.assertEqual(h['sessions'][0]['version'],2);self.assertEqual(h['revisions'][0]['content'],'Original')
    def test_api_15_stale_version(self):
        _,d=self.call(self.psi,'sessions','POST',{'patient_id':1,'content':'Original'});self.assertEqual(self.call(self.psi,'sessions/'+str(d['id']),'PATCH',{'version':0,'content':'Cambio','reason':'Motivo'})[0],409)
    def test_api_16_no_delete(self):
        _,d=self.call(self.psi,'sessions','POST',{'patient_id':1,'content':'Original'});self.assertEqual(self.call(self.psi,'sessions/'+str(d['id']),'DELETE')[0],403)
    def test_api_17_reprogram_and_cancel(self):
        _,a=self.reserve();self.assertEqual(self.call(self.psi,'appointments/'+str(a['id']),'PATCH',{'version':1,'start':'2026-12-14T10:00','end':'2026-12-14T10:45'})[0],200);self.assertEqual(self.call(self.admin,'appointments/'+str(a['id']),'PATCH',{'version':2,'status':'cancelled'})[0],200)
    def test_api_18_report_scope(self):self.assertEqual(self.call(self.patient,'reports')[0],403);self.assertEqual(self.call(self.admin,'reports')[0],200)
    def test_api_19_schedule_conflict(self):
        self.reserve();self.assertEqual(self.call(self.admin,'schedules/1','PATCH',{'start':'10:00','end':'18:00'})[0],409)
    def test_api_20_backup_restore(self):
        self.reserve();target=Path(self.tmp.name)/'copy.db'
        with app.connect() as c,sqlite3.connect(target) as dest:c.backup(dest)
        with sqlite3.connect(target) as c:self.assertEqual(c.execute('SELECT count(*) FROM appointments').fetchone()[0],1);self.assertEqual(c.execute('PRAGMA integrity_check').fetchone()[0],'ok')
    def test_api_21_logout(self):self.assertEqual(self.call(self.admin,'logout','POST')[0],200);self.assertEqual(self.call(self.admin,'me')[0],401)
    def test_api_22_patient_own_list(self):
        _,rows=self.call(self.patient,'patients');self.assertEqual([p['id'] for p in rows],[1])
if __name__=='__main__':unittest.main()
