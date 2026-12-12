"""Prototipo funcional local. Python 3.10+ y biblioteca estándar."""
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from pathlib import Path
import sqlite3,json,hashlib,hmac,secrets,os,time,argparse
from urllib.parse import urlparse,parse_qs
from datetime import datetime
from http.cookies import SimpleCookie
ROOT=Path(__file__).resolve().parent
DB=Path(os.environ.get('CLINIC_DB',str(ROOT/'data/clinic.db')))
TOKENS={}

def connect():
    c=sqlite3.connect(DB,timeout=5);c.row_factory=sqlite3.Row;c.execute('PRAGMA foreign_keys=ON');return c

def hashed(password,salt=None):
    salt=salt or secrets.token_hex(16)
    return salt+':'+hashlib.pbkdf2_hmac('sha256',password.encode(),salt.encode(),150000).hex()

def check(password,value):
    salt,_=value.split(':');return hmac.compare_digest(hashed(password,salt),value)

def init_db():
    DB.parent.mkdir(parents=True,exist_ok=True)
    with connect() as c:
        c.executescript('''
        CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,name TEXT NOT NULL,email TEXT NOT NULL UNIQUE,password TEXT NOT NULL,role TEXT NOT NULL CHECK(role IN ('admin','psychologist','patient')));
        CREATE TABLE IF NOT EXISTS patients(id INTEGER PRIMARY KEY,name TEXT NOT NULL,document TEXT UNIQUE NOT NULL,email TEXT NOT NULL DEFAULT '',user_id INTEGER UNIQUE REFERENCES users(id));
        CREATE TABLE IF NOT EXISTS assigned(patient_id INTEGER REFERENCES patients(id),psychologist_id INTEGER REFERENCES users(id),PRIMARY KEY(patient_id,psychologist_id));
        CREATE TABLE IF NOT EXISTS schedules(id INTEGER PRIMARY KEY,psychologist_id INTEGER REFERENCES users(id),day INTEGER NOT NULL CHECK(day BETWEEN 0 AND 6),start TEXT NOT NULL,end TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS appointments(id INTEGER PRIMARY KEY,patient_id INTEGER REFERENCES patients(id),psychologist_id INTEGER REFERENCES users(id),start TEXT NOT NULL,end TEXT NOT NULL,status TEXT NOT NULL DEFAULT 'confirmed' CHECK(status IN ('confirmed','cancelled')),version INTEGER NOT NULL DEFAULT 1);
        CREATE TABLE IF NOT EXISTS sessions(id INTEGER PRIMARY KEY,patient_id INTEGER REFERENCES patients(id),author_id INTEGER REFERENCES users(id),date TEXT NOT NULL,content TEXT NOT NULL,version INTEGER NOT NULL DEFAULT 1);
        CREATE TABLE IF NOT EXISTS revisions(id INTEGER PRIMARY KEY,session_id INTEGER REFERENCES sessions(id),author_id INTEGER REFERENCES users(id),date TEXT NOT NULL,content TEXT NOT NULL,reason TEXT NOT NULL,version INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY,actor_id INTEGER REFERENCES users(id),action TEXT NOT NULL,entity_id INTEGER,date TEXT NOT NULL);
        CREATE INDEX IF NOT EXISTS idx_appointments_interval ON appointments(psychologist_id,start,end);
        ''')
        if not c.execute('SELECT 1 FROM users').fetchone():
            for name,email,password,role in [('Administrador Demo','admin@demo.test','AdminDemo123!','admin'),('Andrea Salas','psicologo@demo.test','PsicoDemo123!','psychologist'),('Lucía Torres','paciente@demo.test','PacienteDemo123!','patient')]:
                c.execute('INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)',(name,email,hashed(password),role))
            c.execute("INSERT INTO patients(name,document,email,user_id) VALUES('Lucía Torres','DEMO-001','paciente@demo.test',3)")
            c.execute("INSERT INTO patients(name,document,email) VALUES('Carlos Medina','DEMO-002','carlos@example.test')")
            c.executemany('INSERT INTO assigned VALUES(?,2)',[(1,),(2,)])
            c.executemany("INSERT INTO schedules(psychologist_id,day,start,end) VALUES(2,?,'08:00','18:00')",[(i,) for i in range(7)])

def now():return datetime.now().isoformat(timespec='seconds')
def audit(c,u,action,entity=None):c.execute('INSERT INTO audit(actor_id,action,entity_id,date) VALUES(?,?,?,?)',(u['id'],action,entity,now()))
class Problem(Exception):
    def __init__(self,status,message):self.status=status;self.message=message

def require(condition,message='Operación no autorizada',status=403):
    if not condition:raise Problem(status,message)
def needed(data,key):
    value=str(data.get(key,'')).strip();require(bool(value),'Campo requerido: '+key,400);return value

def accessible(c,u,pid):
    return u['role']=='psychologist' and c.execute('SELECT 1 FROM assigned WHERE patient_id=? AND psychologist_id=?',(pid,u['id'])).fetchone()

def validate_slot(c,psych,start,end,exclude=0):
    try:s=datetime.fromisoformat(start);e=datetime.fromisoformat(end)
    except ValueError:raise Problem(400,'Fecha u hora inválida')
    require(s.tzinfo is None and e.tzinfo is None,'Usa fecha local sin zona horaria en este prototipo',400)
    require(start==s.isoformat(timespec='minutes') and end==e.isoformat(timespec='minutes'),'Usa precisión de minutos: AAAA-MM-DDTHH:MM',400)
    require(s<e and s.date()==e.date(),'Intervalo inválido: inicio debe ser menor que fin en el mismo día',400)
    require(c.execute("SELECT 1 FROM users WHERE id=? AND role='psychologist'",(psych,)).fetchone(),'Psicólogo inexistente',400)
    require(c.execute('SELECT 1 FROM schedules WHERE psychologist_id=? AND day=? AND start<=? AND end>=?',(psych,s.weekday(),s.strftime('%H:%M'),e.strftime('%H:%M'))).fetchone(),'Fuera del horario del psicólogo',409)
    require(not c.execute("SELECT 1 FROM appointments WHERE psychologist_id=? AND status='confirmed' AND start<? AND end>? AND id<>?",(psych,end,start,exclude)).fetchone(),'La franja ya está ocupada',409)

class Server(ThreadingHTTPServer):
    request_queue_size = 64
    daemon_threads = True

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def send_json(self,data,status=200,cookie=None):
        payload=json.dumps(data,ensure_ascii=False).encode();self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(payload)));self.send_header('Cache-Control','no-store')
        if cookie:self.send_header('Set-Cookie',cookie)
        self.end_headers();self.wfile.write(payload)
    def user(self,c):
        cookie=SimpleCookie();cookie.load(self.headers.get('Cookie',''));token=cookie.get('session');s=TOKENS.get(token.value) if token else None
        require(s and s[1]>time.time(),'Inicia sesión',401)
        return dict(c.execute('SELECT id,name,email,role FROM users WHERE id=?',(s[0],)).fetchone())
    def do_GET(self):self.dispatch('GET')
    def do_POST(self):self.dispatch('POST')
    def do_PATCH(self):self.dispatch('PATCH')
    def do_DELETE(self):self.dispatch('DELETE')
    def dispatch(self,method):
        path=urlparse(self.path).path
        if not path.startswith('/api/'):
            if method!='GET':return self.send_json({'error':'Método no permitido'},405)
            target=ROOT/'web/index.html'
            if path not in ('/','/index.html'):return self.send_json({'error':'No encontrado'},404)
            data=target.read_bytes();self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data);return
        try:
            length=int(self.headers.get('Content-Length',0));require(length<=100000,'Solicitud demasiado grande',413)
            data=json.loads(self.rfile.read(length)) if length else {}
            with connect() as c:
                if path=='/api/health' and method=='GET':
                    return self.send_json({'status':'ok'})
                if path=='/api/login' and method=='POST':
                    u=c.execute('SELECT * FROM users WHERE email=?',(data.get('email'),)).fetchone()
                    require(u and check(str(data.get('password','')),u['password']),'Credenciales incorrectas',401)
                    token=secrets.token_urlsafe(32);TOKENS[token]=(u['id'],time.time()+3600)
                    return self.send_json({'user':dict((k,u[k]) for k in ['id','name','email','role'])},cookie='session='+token+'; HttpOnly; SameSite=Strict; Path=/; Max-Age=3600')
                u=self.user(c)
                if method!='GET':
                    origin=self.headers.get('Origin')
                    require(not origin or origin in ('http://'+self.headers.get('Host',''),'https://'+self.headers.get('Host','')),'Origen no permitido',403)
                if path=='/api/logout' and method=='POST':
                    cookies=SimpleCookie();cookies.load(self.headers.get('Cookie',''));TOKENS.pop(cookies['session'].value,None)
                    return self.send_json({'ok':True},cookie='session=; HttpOnly; SameSite=Strict; Path=/; Max-Age=0')
                if path=='/api/me':return self.send_json({'user':u})
                if path=='/api/psychologists' and method=='GET':return self.send_json([dict(r) for r in c.execute("SELECT id,name FROM users WHERE role='psychologist'")])
                if path=='/api/schedules' and method=='GET':return self.send_json([dict(r) for r in c.execute('SELECT s.*,u.name FROM schedules s JOIN users u ON u.id=s.psychologist_id')])
                if path.startswith('/api/schedules/') and method=='PATCH':
                    require(u['role'] in ('admin','psychologist'));sid=int(path.split('/')[-1]);c.execute('BEGIN IMMEDIATE');old=c.execute('SELECT * FROM schedules WHERE id=?',(sid,)).fetchone();require(old,'Horario inexistente',404);require(u['role']=='admin' or old['psychologist_id']==u['id'])
                    start=needed(data,'start');end=needed(data,'end')
                    try:datetime.strptime(start,'%H:%M');datetime.strptime(end,'%H:%M')
                    except ValueError:raise Problem(400,'Formato de hora inválido')
                    require(start<end,'Intervalo inválido',400)
                    for a in c.execute("SELECT start,end FROM appointments WHERE psychologist_id=? AND status='confirmed'",(old['psychologist_id'],)):
                        dt=datetime.fromisoformat(a['start'])
                        if dt.weekday()==old['day']:require(a['start'][11:16]>=start and a['end'][11:16]<=end,'El cambio afecta citas confirmadas',409)
                    c.execute('UPDATE schedules SET start=?,end=? WHERE id=?',(start,end,sid));audit(c,u,'update_schedule',sid);c.commit();return self.send_json({'ok':True})
                if path=='/api/patients' and method=='GET':
                    sql='SELECT p.* FROM patients p';args=[]
                    if u['role']=='patient':sql+=' WHERE user_id=?';args=[u['id']]
                    elif u['role']=='psychologist':sql+=' JOIN assigned a ON a.patient_id=p.id WHERE a.psychologist_id=?';args=[u['id']]
                    return self.send_json([dict(r) for r in c.execute(sql,args)])
                if path=='/api/patients' and method=='POST':
                    require(u['role']=='admin');name=needed(data,'name');doc=needed(data,'document');psych=int(data.get('psychologist_id',2));require(c.execute("SELECT 1 FROM users WHERE id=? AND role='psychologist'",(psych,)).fetchone(),'Profesional inválido',400)
                    pid=c.execute('INSERT INTO patients(name,document,email) VALUES(?,?,?)',(name,doc,str(data.get('email','')))).lastrowid;c.execute('INSERT INTO assigned VALUES(?,?)',(pid,psych));audit(c,u,'create_patient',pid);c.commit();return self.send_json({'id':pid},201)
                if path=='/api/appointments' and method=='GET':
                    sql='SELECT a.*,p.name patient,u.name psychologist FROM appointments a JOIN patients p ON p.id=a.patient_id JOIN users u ON u.id=a.psychologist_id';args=[]
                    if u['role']=='patient':sql+=' WHERE p.user_id=?';args=[u['id']]
                    elif u['role']=='psychologist':sql+=' WHERE a.psychologist_id=?';args=[u['id']]
                    return self.send_json([dict(r) for r in c.execute(sql+' ORDER BY a.start',args)])
                if path=='/api/appointments' and method=='POST':
                    pid=int(needed(data,'patient_id'));psych=int(needed(data,'psychologist_id'));start=needed(data,'start');end=needed(data,'end');c.execute('BEGIN IMMEDIATE')
                    require(c.execute('SELECT 1 FROM patients WHERE id=?',(pid,)).fetchone(),'Paciente inexistente',400)
                    if u['role']=='patient':require(c.execute('SELECT 1 FROM patients WHERE id=? AND user_id=?',(pid,u['id'])).fetchone())
                    if u['role']=='psychologist':require(psych==u['id'] and accessible(c,u,pid))
                    validate_slot(c,psych,start,end);aid=c.execute('INSERT INTO appointments(patient_id,psychologist_id,start,end) VALUES(?,?,?,?)',(pid,psych,start,end)).lastrowid;audit(c,u,'create_appointment',aid);c.commit();return self.send_json({'id':aid},201)
                if path.startswith('/api/appointments/') and method=='PATCH':
                    require(u['role'] in ('admin','psychologist'));aid=int(path.split('/')[-1]);c.execute('BEGIN IMMEDIATE');a=c.execute('SELECT * FROM appointments WHERE id=?',(aid,)).fetchone();require(a,'Cita inexistente',404);require(u['role']=='admin' or a['psychologist_id']==u['id']);require(a['version']==int(data.get('version',0)),'Versión desactualizada',409)
                    if data.get('status')=='cancelled':c.execute("UPDATE appointments SET status='cancelled',version=version+1 WHERE id=?",(aid,))
                    else:
                        require(a['status']=='confirmed','Cita cancelada',409);start=needed(data,'start');end=needed(data,'end');validate_slot(c,a['psychologist_id'],start,end,aid);c.execute('UPDATE appointments SET start=?,end=?,version=version+1 WHERE id=?',(start,end,aid))
                    audit(c,u,'update_appointment',aid);c.commit();return self.send_json({'ok':True})
                if path.startswith('/api/history/') and method=='GET':
                    pid=int(path.split('/')[-1]);require(accessible(c,u,pid));patient=c.execute('SELECT * FROM patients WHERE id=?',(pid,)).fetchone();sessions=[dict(r) for r in c.execute('SELECT * FROM sessions WHERE patient_id=? ORDER BY date DESC',(pid,))];revs=[dict(r) for r in c.execute('SELECT r.* FROM revisions r JOIN sessions s ON s.id=r.session_id WHERE s.patient_id=?',(pid,))];audit(c,u,'consult_history',pid);c.commit();return self.send_json({'patient':dict(patient),'sessions':sessions,'revisions':revs})
                if path=='/api/sessions' and method=='POST':
                    pid=int(needed(data,'patient_id'));require(accessible(c,u,pid));content=needed(data,'content');sid=c.execute('INSERT INTO sessions(patient_id,author_id,date,content) VALUES(?,?,?,?)',(pid,u['id'],now(),content)).lastrowid;audit(c,u,'create_session',sid);c.commit();return self.send_json({'id':sid},201)
                if path.startswith('/api/sessions/'):
                    sid=int(path.split('/')[-1]);require(method=='PATCH','Las sesiones no se eliminan',403);c.execute('BEGIN IMMEDIATE');s=c.execute('SELECT * FROM sessions WHERE id=?',(sid,)).fetchone();require(s,'Sesión inexistente',404);require(accessible(c,u,s['patient_id']));require(s['version']==int(data.get('version',0)),'Versión desactualizada',409);content=needed(data,'content');reason=needed(data,'reason');c.execute('INSERT INTO revisions(session_id,author_id,date,content,reason,version) VALUES(?,?,?,?,?,?)',(sid,u['id'],now(),s['content'],reason,s['version']));c.execute('UPDATE sessions SET content=?,version=version+1 WHERE id=?',(content,sid));audit(c,u,'correct_session',sid);c.commit();return self.send_json({'ok':True})
                if path=='/api/reports' and method=='GET':
                    require(u['role']=='admin');q=parse_qs(urlparse(self.path).query);start=q.get('from',['0000'])[0];end=q.get('to',['9999'])[0];require(start<=end,'Rango de reporte inválido',400);rows=[dict(r) for r in c.execute("SELECT u.name psychologist,count(*) total FROM appointments a JOIN users u ON u.id=a.psychologist_id WHERE a.start>=? AND a.start<=? AND a.status='confirmed' GROUP BY u.id",(start,end+'T23:59:59'))];return self.send_json(rows)
                raise Problem(404,'Recurso no encontrado')
        except Problem as e:self.send_json({'error':e.message},e.status)
        except (ValueError,TypeError,json.JSONDecodeError):self.send_json({'error':'Datos inválidos'},400)
        except sqlite3.IntegrityError:self.send_json({'error':'Registro duplicado o referencia inválida'},409)
        except sqlite3.OperationalError:self.send_json({'error':'Base de datos temporalmente no disponible'},503)
        except Exception:self.send_json({'error':'Error interno'},500)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--port',type=int,default=int(os.environ.get('PORT','8000')));parser.add_argument('--host',default=os.environ.get('CLINIC_HOST','127.0.0.1'));args=parser.parse_args();init_db();print(f'Salud Emocional: http://127.0.0.1:{args.port}',flush=True);Server((args.host,args.port),Handler).serve_forever()
