# Salud Emocional · DAS

Prototipo funcional local y entregable académico de Diseño y Arquitectura de Software, UNSA 2026-B. Autor: Jeremy Jeison Cruz Gallegos.

## Ejecutar en tres pasos

Requiere Python 3.10+ y Git. No necesita instalar paquetes Python, Angular, Node ni MySQL.

```bash
git clone https://github.com/JeremyCruzGallegos/DAS.git
cd DAS
python app.py
```

En Linux puede ser necesario `python3 app.py`; en Windows, `py -3 app.py`.
Abre **http://127.0.0.1:8000** en Chrome, Edge o Firefox. Mantén abierta la consola.
Si el puerto está ocupado: `python app.py --port 8001`.

## Cuentas de demostración

| Rol | Correo | Contraseña |
|---|---|---|
| Administrador | admin@demo.test | AdminDemo123! |
| Psicólogo | psicologo@demo.test | PsicoDemo123! |
| Paciente | paciente@demo.test | PacienteDemo123! |

Solo contienen datos ficticios. Las cuentas se crean la primera vez; la persistencia queda en `data/clinic.db`, excluida de Git.

## Funciones implementadas

- Inicio y cierre de sesión, cookie HttpOnly y comprobación de permisos en servidor.
- Administrador: registrar pacientes y asignarlos al profesional; consultar y gestionar citas; modificar horarios; reportes agregados.
- Psicólogo: pacientes asignados, agenda propia, reprogramación, consulta de historia, registro y corrección de sesiones conservando versiones anteriores.
- Paciente: consultar sus propias citas y registrar nuevas reservas.
- SQLite real: transacciones, rechazo de reservas solapadas, control de versiones y auditoría sin contenido clínico.
- Respaldo consistente mediante `python backup.py copias/demo.db`.

## Los cuatro entregables

| Requisito | Evidencia |
|---|---|
| Repositorio Git | Este repositorio, historial y fuentes |
| Informe técnico | [Informe completo en Markdown](docs/INFORME_TECNICO.md) y Word editable entregado por separado en la carpeta de Drive del autor |
| Pruebas y experimentos | `tests/`, `experiments/`, `evidence/` |
| Mockups | `mockups/index.html`, siete imágenes SVG editables y [modelo de navegación](docs/diagrams/AF05_navegacion.svg) |

Los mockups son diseños de referencia, no capturas de ejecución. La interfaz real se sirve desde `web/index.html` y lee la API.

## Verificación reproducible

Desde la raíz del repositorio:

```bash
python -m unittest discover -s tests -v
python experiments/run.py
python experiments/api_concurrency.py
```

La ejecución registrada incluye **38 pruebas correctas**: 16 de reglas en memoria y 22 de la API HTTP con SQLite. Los JSON de experimentos y el registro de consola se conservan en `evidence/`. El experimento HTTP comprueba 2, 10 y 20 peticiones simultáneas sobre una misma franja.

Las pruebas usan bases temporales y no modifican tus datos de demostración. `experiments/run.py` fuerza una condición de carrera con una barrera; no representa carga aleatoria de producción.

## Guion de demostración de cinco minutos

1. Ingresa como administrador. En **Pacientes**, registra una ficha ficticia y asígnala a Andrea Salas.
2. En **Citas**, reserva una franja dentro de 08:00–18:00. Intenta otra reserva que se solape: debe rechazarse.
3. Cierra sesión e ingresa como psicólogo. Abre el paciente asignado, registra una sesión y corrígela con un motivo. La versión anterior permanece visible.
4. Ingresa como paciente. Solo aparecerá su propia ficha y sus citas; no verá historias clínicas ni reportes administrativos.
5. Ejecuta las pruebas y el experimento HTTP. Enseña la salida y los archivos de evidencia.

## Arquitectura objetivo y decisiones del prototipo

| Aspecto | Objetivo documentado | Prototipo entregado |
|---|---|---|
| Presentación | Angular/TypeScript | HTML/CSS/JavaScript sin compilación |
| Backend | API monolítica modular | API Python con biblioteca estándar |
| Datos | MySQL InnoDB | SQLite local con claves foráneas |
| Concurrencia | Bloqueo por fila de psicólogo | `BEGIN IMMEDIATE`, serializa escritores de toda la BD |
| Transporte | HTTPS, servidor y red privada | HTTP de loopback, solo 127.0.0.1 |
| Historial | Entidades clínicas relacionadas | Vista de ficha de paciente, sesiones y revisiones |

Este prototipo permite demostrar funciones y reglas; no certifica MySQL, Angular, alta disponibilidad ni rendimiento productivo. No incluye gestión de nuevas cuentas por interfaz, diagnóstico clínico automatizado, búsqueda FAISS, recuperación de contraseña ni idempotencia HTTP completa. Las cuentas de demostración son conocidas y el servidor debe usarse localmente con datos ficticios. No almacenes historias reales en este prototipo.

La interfaz está diseñada para escritorio. La inspección automatizada disponible valida sintaxis JavaScript y API; la prueba de navegación en un navegador gráfico queda indicada en `docs/DEMO.md`.
