import unittest,sys,socket,subprocess,tempfile,os,time,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
class StartupTests(unittest.TestCase):
    def test_root_launcher_and_host_port(self):
        with tempfile.TemporaryDirectory() as tmp:
            sock=socket.socket();sock.bind(('127.0.0.1',0));port=sock.getsockname()[1];sock.close()
            env=dict(os.environ,CLINIC_DB=str(Path(tmp)/'boot.db'))
            process=subprocess.Popen([sys.executable,str(ROOT/'app.py'),'--host','127.0.0.1','--port',str(port)],cwd=ROOT,env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            try:
                for _ in range(100):
                    if process.poll() is not None:self.fail('El servidor terminó antes de iniciar')
                    try:
                        with urllib.request.urlopen(f'http://127.0.0.1:{port}/api/health',timeout=.3) as response:
                            self.assertEqual(json.load(response),{'status':'ok'})
                        break
                    except OSError:time.sleep(.05)
                else:self.fail('El servidor no respondió en el tiempo de inicio')
            finally:
                process.terminate();process.wait(timeout=5)
if __name__=='__main__':unittest.main()
