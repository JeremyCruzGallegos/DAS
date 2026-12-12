# Salud Emocional · Entrega final

**Diseño y Arquitectura de Software · UNSA 2026-B**  
**Estudiante:** Jeremy Jeison Cruz Gallegos

Prototipo funcional de una clínica psicológica con servidor Python, persistencia SQLite, acceso por roles, pacientes, citas, horarios, sesiones con revisiones y reportes. Este repositorio contiene los cuatro entregables solicitados.

## Los cuatro entregables

| Entregable | Acceso directo |
|---|---|
| **1. Repositorio Git y código del prototipo** | [Código, servidor e interfaz](01_Repositorio_y_Prototipo/) · [Historial de cambios](https://github.com/JeremyCruzGallegos/DAS/commits/main) |
| **2. Informe técnico completo** | **[Leer el informe en GitHub — formato Markdown](02_Informe_Tecnico/INFORME_TECNICO.md)** · [PDF](02_Informe_Tecnico/Informe_Tecnico_Final.pdf) · [Word editable](02_Informe_Tecnico/Informe_Tecnico_Final.docx) |
| **3. Pruebas y experimentos** | [Guía y resultados](03_Pruebas_y_Experimentos/README.md) · [Registro de pruebas](03_Pruebas_y_Experimentos/evidence/tests.txt) · [Experimento sobre la API](03_Pruebas_y_Experimentos/evidence/api_experiment.json) |
| **4. Mockups** | [Ver los siete mockups más abajo](#mockups-del-sistema) · [Archivos editables y navegación](04_Mockups/) |

**El informe y las imágenes están dentro del repositorio. No es necesario acceder a Google Drive para revisarlos.**

**Verificación actual:** 40 pruebas correctas y 70 enlaces locales comprobados antes de incorporar las referencias adicionales de versión.

## Ejecutar el prototipo

Requiere Python 3.10 o posterior. No necesita instalar paquetes con pip ni configurar MySQL.

```bash
git clone https://github.com/JeremyCruzGallegos/DAS.git
cd DAS
python app.py
```

Abre **http://127.0.0.1:8000**. En Linux puede ser necesario `python3 app.py`; en Windows, `py -3 app.py`. Mantén abierta la consola.

Si el puerto está ocupado: `python app.py --port 8001`.

### Cuentas de demostración

| Rol | Correo | Contraseña |
|---|---|---|
| Administrador | admin@demo.test | AdminDemo123! |
| Psicólogo | psicologo@demo.test | PsicoDemo123! |
| Paciente | paciente@demo.test | PacienteDemo123! |

Los datos se crean automáticamente en `01_Repositorio_y_Prototipo/data/clinic.db` y se mantienen entre reinicios. La base se excluye de Git. Utiliza exclusivamente datos ficticios.

### Revisión desde el navegador

El proyecto incluye configuración para **GitHub Codespaces**: abre **Code → Codespaces → Create codespace on main**. Al iniciar el contenedor, se inicia el servidor y se reenvía el puerto 8000. Ábrelo desde **Ports → Open in Browser**.

Para que el docente acceda sin iniciar un entorno propio, el propietario puede compartir la dirección del puerto mientras el Codespace siga activo; la disponibilidad y visibilidad dependen de la configuración de la cuenta. **El enlace del repositorio contiene la entrega, pero no es por sí mismo un servidor ejecutándose permanentemente.**

También se incluye [configuración Docker y guía de despliegue Python](01_Repositorio_y_Prototipo/DESPLIEGUE.md). GitHub Pages no ejecuta este backend.

## Qué puede demostrar el docente

1. Como **administrador**, registrar un paciente y asignarlo al profesional.
2. Crear una cita entre 08:00 y 18:00. Repetir una franja ocupada para observar el conflicto.
3. Reprogramar o cancelar una cita y consultar reportes por fecha y profesional.
4. Como **psicólogo**, abrir un paciente asignado, registrar una sesión y corregirla con motivo. La versión anterior se conserva.
5. Como **paciente**, consultar solo sus propias citas y registrar una reserva.
6. Ejecutar las pruebas y contrastar la salida con las evidencias.

[Guion detallado de demostración y capturas](02_Informe_Tecnico/DEMO.md).

## Pruebas y experimentos

```bash
python -m unittest discover -s 03_Pruebas_y_Experimentos/tests -v
python 03_Pruebas_y_Experimentos/experiments/run.py
python 03_Pruebas_y_Experimentos/experiments/api_concurrency.py
```

La entrega inicial registró **38 pruebas correctas**: 16 del modelo de reglas y 22 de integración con la API real y SQLite. Las verificaciones del arranque y de configuración añadidas se describen en la [guía de pruebas](03_Pruebas_y_Experimentos/README.md).

En el experimento HTTP, con 2, 10 y 20 solicitudes simultáneas a una misma franja, se persistió una cita y las restantes recibieron conflicto. Los archivos JSON contienen las mediciones locales y su alcance. No son resultados de MySQL ni de un despliegue productivo.

La configuración de [GitHub Actions](.github/workflows/tests.yml) ejecuta las verificaciones a partir de una descarga limpia.

## Mockups del sistema

Los siguientes diseños muestran las pantallas y navegación previstas. **Son mockups con datos ficticios, no capturas de una prueba de navegador.** La interfaz funcional se encuentra en `01_Repositorio_y_Prototipo/web/index.html` y debe abrirse mediante el servidor.

### M01 · Acceso por roles

Formulario de ingreso para administrador, psicólogo y paciente.

![M01 Acceso por roles](04_Mockups/screens/M01_acceso.png)

[Editar SVG de acceso](04_Mockups/screens/M01_acceso.svg)

### M02 · Resumen de atención

Indicadores y próximas actividades dentro del ámbito del usuario.

![M02 Resumen de atención](04_Mockups/screens/M02_resumen.png)

[Editar SVG del resumen](04_Mockups/screens/M02_resumen.svg)

### M03 · Agenda de citas

Consulta y gestión de reservas según permisos.

![M03 Agenda de citas](04_Mockups/screens/M03_citas.png)

[Editar SVG de agenda](04_Mockups/screens/M03_citas.svg)

### M04 · Gestión de pacientes

Ficha administrativa y acceso a pacientes asignados.

![M04 Gestión de pacientes](04_Mockups/screens/M04_pacientes.png)

[Editar SVG de pacientes](04_Mockups/screens/M04_pacientes.svg)

### M05 · Historia clínica y sesiones

Consulta por psicólogo autorizado y correcciones con historial.

![M05 Historia clínica y sesiones](04_Mockups/screens/M05_historia.png)

[Editar SVG de historia clínica](04_Mockups/screens/M05_historia.svg)

### M06 · Reportes administrativos

Información agregada por fechas y profesional.

![M06 Reportes administrativos](04_Mockups/screens/M06_reportes.png)

[Editar SVG de reportes](04_Mockups/screens/M06_reportes.svg)

### M07 · Reserva de cita

Formulario de selección de paciente, profesional e intervalo.

![M07 Reserva de cita](04_Mockups/screens/M07_reserva.png)

[Editar SVG de reserva](04_Mockups/screens/M07_reserva.svg)

### Modelo de navegación

![Navegación por roles](02_Informe_Tecnico/diagrams/AF05_navegacion.png)

[Diagrama editable](02_Informe_Tecnico/diagrams/AF05_navegacion.svg). Para explorar la maqueta sin servidor, descarga el repositorio y abre `04_Mockups/index.html`.

## Alcance técnico

| Aspecto | Arquitectura objetivo | Prototipo funcional |
|---|---|---|
| Presentación | Angular/TypeScript | HTML/CSS/JavaScript |
| Servidor | API monolítica modular | Python con biblioteca estándar |
| Datos | MySQL InnoDB | SQLite persistente |
| Concurrencia | Bloqueo por fila de psicólogo | Transacción `BEGIN IMMEDIATE` |
| Transporte | HTTPS y red privada | HTTP local; proxy HTTPS al desplegar |

[Alcance y limitaciones](02_Informe_Tecnico/LIMITACIONES.md). No se implementan aún alta de cuentas por interfaz, recuperación de contraseña, CRUD de diagnósticos, búsqueda FAISS ni idempotencia HTTP completa. Las cuentas conocidas son de demostración.
