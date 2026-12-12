import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"01_Repositorio_y_Prototipo"))
import unittest
from concurrent.futures import ThreadPoolExecutor
from src.clinic import Clinic, Conflict, Forbidden

class ArchitectureTests(unittest.TestCase):
    def setUp(self): self.c = Clinic(); self.admin = ('admin','a1'); self.psi = ('psychologist','psi1')
    def reserve(self,s=540,e=600,**kw): return self.c.reserve(self.admin,'p1','psi1',s,e,**kw)
    def test_01_valid_reservation(self): self.assertEqual(self.reserve().id,1)
    def test_02_invalid_interval(self):
        with self.assertRaises(ValueError): self.reserve(600,540)
    def test_03_overlap(self):
        self.reserve()
        with self.assertRaises(Conflict): self.reserve(570,630)
    def test_04_adjacent_allowed(self): self.reserve(); self.assertEqual(self.reserve(600,660).id,2)
    def test_05_patient_scope(self):
        with self.assertRaises(Forbidden): self.c.reserve(('patient','p2'),'p1','psi1',540,600)
    def test_06_psychologist_scope(self):
        with self.assertRaises(Forbidden): self.c.reserve(('psychologist','psi2'),'p1','psi1',540,600)
    def test_07_concurrent_same_slot(self):
        def attempt(_):
            try: self.reserve(); return 1
            except Conflict:return 0
        with ThreadPoolExecutor(max_workers=20) as pool: self.assertEqual(sum(pool.map(attempt,range(20))),1)
    def test_08_idempotent(self): self.assertIs(self.reserve(key='r1'),self.reserve(key='r1')); self.assertEqual(len(self.c.appointments),1)
    def test_09_idempotent_payload_conflict(self):
        self.reserve(key='r1')
        with self.assertRaises(Conflict): self.reserve(600,660,key='r1')
    def test_10_admin_no_clinical_access(self):
        with self.assertRaises(Forbidden): self.c.consult(self.admin,'p1')
    def test_11_assigned_clinical_access(self): self.assertEqual(self.c.consult(self.psi,'p1')['patient'],'p1')
    def test_12_unassigned_clinical_access(self):
        with self.assertRaises(Forbidden): self.c.consult(self.psi,'p2')
    def test_13_session_revision(self):
        n=self.c.save_session(self.psi,'p1','Original');self.c.correct_session(self.psi,n,1,'Corrección','Precisión')
        self.assertEqual(self.c.revisions[0]['content'],'Original');self.assertEqual(self.c.sessions[n]['version'],2)
    def test_14_stale_session(self):
        n=self.c.save_session(self.psi,'p1','Original');self.c.correct_session(self.psi,n,1,'Cambio','Motivo')
        with self.assertRaises(Conflict):self.c.correct_session(self.psi,n,1,'Cambio 2','Motivo')
    def test_15_no_delete(self):
        n=self.c.save_session(self.psi,'p1','Texto')
        with self.assertRaises(Forbidden):self.c.delete_session(self.psi,n)
        self.assertIn(n,self.c.sessions)
    def test_16_blank_session(self):
        with self.assertRaises(ValueError):self.c.save_session(self.psi,'p1',' ')
if __name__=='__main__':unittest.main()
