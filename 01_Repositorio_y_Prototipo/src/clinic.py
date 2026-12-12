"""Prototipo de reglas arquitectónicas; datos en memoria, sin API ni MySQL."""
from dataclasses import dataclass
from threading import RLock

class Forbidden(Exception): pass
class Conflict(Exception): pass

@dataclass
class Appointment:
    id: int
    patient: str
    psychologist: str
    start: int
    end: int

class Clinic:
    def __init__(self):
        self.guard = RLock()
        self.appointments = []
        self.sessions = {}
        self.revisions = []
        self.requests = {}
        self.assigned = {('psi1', 'p1')}

    def reserve(self, actor, patient, psychologist, start, end, key=None):
        role, identity = actor
        if role not in ('admin', 'psychologist', 'patient'):
            raise Forbidden('Rol sin acceso')
        if role == 'patient' and identity != patient:
            raise Forbidden('Solo citas propias')
        if role == 'psychologist' and identity != psychologist:
            raise Forbidden('Solo agenda propia')
        if start >= end or not 480 <= start < end <= 1080:
            raise ValueError('Intervalo fuera de horario o invertido')
        payload = (patient, psychologist, start, end)
        # El bloqueo global simplifica el experimento; producción usa fila por psicólogo.
        with self.guard:
            request_key = (actor, key)
            if key and request_key in self.requests:
                old_payload, appointment = self.requests[request_key]
                if old_payload != payload:
                    raise Conflict('Clave repetida con otros datos')
                return appointment
            if any(a.psychologist == psychologist and a.start < end and a.end > start
                   for a in self.appointments):
                raise Conflict('Franja ocupada')
            a = Appointment(len(self.appointments) + 1, *payload)
            self.appointments.append(a)
            if key:
                self.requests[request_key] = (payload, a)
            return a

    def consult(self, actor, patient):
        if actor[0] != 'psychologist' or (actor[1], patient) not in self.assigned:
            raise Forbidden('Sin relación asistencial autorizada')
        return {'patient': patient, 'history': 'Datos ficticios del experimento'}

    def save_session(self, actor, patient, content):
        self.consult(actor, patient)
        if not content.strip():
            raise ValueError('Contenido vacío')
        with self.guard:
            n = len(self.sessions) + 1
            self.sessions[n] = {'patient': patient, 'content': content, 'version': 1}
            return n

    def correct_session(self, actor, session_id, version, content, reason):
        if not content.strip() or not reason.strip():
            raise ValueError('Corrección y motivo obligatorios')
        with self.guard:
            s = self.sessions[session_id]
            self.consult(actor, s['patient'])
            if version != s['version']:
                raise Conflict('Versión obsoleta')
            self.revisions.append(dict(s, session_id=session_id, reason=reason))
            s.update(content=content, version=version + 1)

    def delete_session(self, actor, session_id):
        raise Forbidden('ILA-0056: no eliminar sesiones')
