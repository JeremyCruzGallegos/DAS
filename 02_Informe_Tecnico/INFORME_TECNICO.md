# Informe técnico final de Salud Emocional

**Navegación de la entrega:** [volver al índice](../README.md) · [PDF](Informe_Tecnico_Final.pdf) · [Word editable](Informe_Tecnico_Final.docx).

**Actualización de organización:** las mediciones y 38 pruebas de la versión académica 4.0 se conservan en [evidencia original](../03_Pruebas_y_Experimentos/evidence/entrega_v4/). Tras reorganizar el proyecto y añadir verificaciones de arranque, la suite actual pasa 40 pruebas; consultar el [registro actualizado](../03_Pruebas_y_Experimentos/evidence/tests.txt). El PDF y Word corresponden a la versión académica 4.0.

Autor: Jeremy Jeison Cruz Gallegos. UNSA 2026-B. Versión 4.0. 11/12/2026.

Repositorio: https://github.com/JeremyCruzGallegos/DAS

Documento editable entregado por separado al autor.

## Historial de revisiones

| Fecha | Versión | Revisión | Nota y V°B° |

| --- | --- | --- | --- |

| 11/12/2026 | 4.0 | Integración del informe, prototipo, pruebas y mockups | Pendiente de evaluación docente |

## Historial de versiones

| Versión | Fecha | Descripción |

| --- | --- | --- |

| 3.0 | 10/12/2026 | Documento base de arquitectura final |

| 4.0 | 11/12/2026 | Corrección de gráficos y referencias; incorporación de prototipo funcional, resultados reproducibles, repositorio y mockups |

## Índice general

1. Descripción del tema a tratar

2. Metodología del proceso

3. Registro de trabajo individual

4. Calificación del estudiante

5. Evaluación del responsable del proyecto

6. Estado del arte y fundamentos

7. Descripción del artefacto y documentación técnica

8. Conclusiones

9. Observaciones y limitaciones

10. Bibliografía

11. Anexos y verificación de entregables

## 1 Descripción del tema a tratar

El presente informe consolida la arquitectura final y un prototipo funcional del Sistema de la Clínica Psicológica Salud Emocional. Integra la estructura del software, sus procesos, el despliegue objetivo, las decisiones de implementación, las pruebas ejecutadas y los diseños de interfaz. La solución se organiza como un monolito modular por capas para mantener separadas la interacción, la autorización, las reglas de negocio y la persistencia.

La arquitectura objetivo mantiene Angular y MySQL de los documentos previos. Para demostrar las reglas sin instalación de infraestructura adicional, el prototipo utiliza HTML/CSS/JavaScript, una API Python y SQLite. Esta adaptación permite ejecutar funciones reales y conservar datos localmente; no acredita una implementación Angular o MySQL.

| Entregable solicitado | Contenido de esta entrega |

| --- | --- |

| Repositorio Git | https://github.com/JeremyCruzGallegos/DAS |

| Informe técnico completo | Este documento y su versión Markdown en 02_Informe_Tecnico/INFORME_TECNICO.md |

| Pruebas y experimentos | 38 pruebas automatizadas; experimento de modelo y experimento HTTP; registros en evidence/ |

| Mockups | Siete diseños SVG editables, imágenes PNG y navegación HTML en mockups/ |

### 1.1 Alcance funcional

El prototipo permite iniciar y cerrar sesión por rol, registrar pacientes y asignarlos a un profesional, registrar y consultar citas, reprogramarlas o cancelarlas con permisos, modificar horarios sin afectar reservas, consultar historias por relación asistencial, registrar y corregir sesiones conservando revisiones y obtener reportes administrativos. Se incluyen usuarios y datos ficticios para la demostración.

La administración de nuevas cuentas desde interfaz, los diagnósticos, la recuperación de contraseña, los reportes por edad o género y la búsqueda semántica no están implementados. La historia clínica del prototipo es una vista de la ficha del paciente y sus sesiones; el diseño objetivo contempla una entidad clínica explícita.

## 2 Metodología del proceso

Se utiliza Kanban en la organización individual del proyecto. El trabajo comprende revisión de antecedentes, modelado, implementación del prototipo, ejecución de pruebas, registro de evidencias y revisión del informe. Una actividad se considera terminada cuando se encuentra versionada, puede reproducirse y coincide con el alcance declarado.

Las decisiones arquitectónicas se registran junto a sus consecuencias. Las incidencias de ejecución se corrigen antes de publicar resultados finales. La documentación distingue requisitos documentados, decisiones propuestas y funciones verificadas, evitando presentar metas de rendimiento o recuperación como mediciones de producción.

## 3 Registro de trabajo individual

El trabajo es individual y corresponde a Jeremy Jeison Cruz Gallegos. El siguiente registro documenta la preparación de esta versión; no se reproducen firmas ni reuniones grupales de los modelos antiguos.

| Fecha | Actividad | Evidencia |

| --- | --- | --- |

| 11/12/2026 | Integración y corrección de arquitectura final | Sección 7 y diagramas AF01–AF05 |

| 11/12/2026 | Implementación y verificación del prototipo | app.py, web/, tests/ y evidence/ |

| 11/12/2026 | Diseño de interfaces y navegación | mockups/ y sección 7.10 |

| Pendiente | Evaluación académica y retroalimentación | Observaciones del docente |

## 4 Calificación del estudiante

| Estudiante | Responsabilidades | Calificación |

| --- | --- | --- |

| Jeremy Jeison Cruz Gallegos | Análisis, diseño, implementación, pruebas y documentación | Pendiente de evaluación docente |

## 5 Evaluación del responsable del proyecto

El mismo estudiante asume la responsabilidad del proyecto y de su desarrollo. La evaluación por pares no aplica en esta modalidad. No se asigna una nota o visto bueno sin evaluación docente.

## 6 Estado del arte y fundamentos

El modelo 4+1 de Kruchten organiza la descripción de arquitectura en perspectivas complementarias y utiliza escenarios para relacionarlas [1]. En este proyecto, las vistas lógica, de procesos y física se conectan mediante los casos de reserva de citas, consulta clínica y registro de sesiones.

UML proporciona recursos para documentar estructura y comportamiento [2]. Los gráficos de esta versión se construyen específicamente para el sistema, y las relaciones se explican en el texto para evitar depender de ejemplos de otros dominios.

Las lecturas con bloqueo y el manejo de interbloqueos de InnoDB fundamentan el diseño objetivo de reservas [3], [4]. La alternativa ejecutable emplea transacciones SQLite, cuya serialización de escritores difiere del bloqueo por fila de MySQL [8]. El experimento local evalúa esta alternativa y no extrapola su rendimiento al despliegue objetivo.

Angular organiza las interfaces mediante componentes [6]. El prototipo utiliza componentes visuales equivalentes en JavaScript directo para facilitar la ejecución local. OWASP ASVS se adopta como referencia para planificar validación de controles de seguridad, sin afirmar certificación o cumplimiento integral [7].

## 7 Descripción del artefacto y documentación técnica

### 7.1 Decisiones arquitectónicas

Se selecciona un monolito modular por capas. La presentación invoca una API central que verifica permisos y coordina los casos de uso; los repositorios o adaptadores de persistencia realizan las consultas. Los módulos comparten una unidad de despliegue y no se representan como microservicios independientes.

| Decisión | Justificación y consecuencia |

| --- | --- |

| ADR-01 Monolito modular | Un autor y datos relacionados; simplifica despliegue y consistencia, pero exige separar responsabilidades. |

| ADR-02 Prototipo SQLite | Evita instalar un servidor de BD. Serializa escritores y requiere migración para validar MySQL. |

| ADR-03 Autorización en API | El menú visible no concede permisos; toda operación valida rol y alcance sobre el paciente. |

| ADR-04 Conservación de sesiones | Las correcciones generan revisiones; no se ofrece eliminación de sesiones, conforme a ILA-0056. |

| ADR-05 Confirmación después de COMMIT | Solo se responde éxito después de persistir. Los conflictos conservan el estado anterior. |

| ADR-06 Datos ficticios | Las cuentas y la información de demostración permiten reproducir pruebas sin usar expedientes reales. |

![Figura AF01. Organización por capas](diagrams/AF01_capas.svg)

### 7.2 Requisitos funcionales y trazabilidad

| ID de entrega | Necesidad de origen | Realización y estado |

| --- | --- | --- |

| RF-01 | Acceso de administrador, psicólogo y paciente | API /login, /me y /logout. Implementado. |

| RF-02 | EDU-0006; ILA-0030 | Alta de pacientes y asignación. Implementado para administrador. |

| RF-03 | EDU-0003; ILA-0013, 0016 y 0020 | Registro y consulta de citas dentro del alcance del rol. Implementado. |

| RF-04 | ILA-0018 | Reprogramación de cita con versión y control de franja. Implementado. |

| RF-05 | ILA-0015 y 0019 | Cancelación conservando registro. Adaptación propuesta e implementada. |

| RF-06 | EDU-0009; ILA-0043 y 0047 | Consulta y modificación del horario semanal. Implementado sobre horarios iniciales. |

| RF-07 | EDU-0005; ILA-0027 | Vista de historia para psicólogo asignado. Implementado con ficha y sesiones. |

| RF-08 | ILA-0053, 0054, 0055 y 0056 | Registro, consulta y corrección de sesiones; rechazo de eliminación. Implementado. |

| RF-09 | EDU-0004; ILA-0022 | Reporte agregado por fecha y psicólogo. Implementado. |

| RF-10 | Gestión de usuarios y diagnósticos | Cuentas de demostración configuradas; alta de cuentas y CRUD de diagnósticos pendientes. |

| RF-11 | Reportes por edad y género | Fuera de la implementación del prototipo actual. |

| RF-12 | Idempotencia de escrituras | Evaluada en modelo en memoria; no implementada en API HTTP. |

Los identificadores RF de esta entrega facilitan la trazabilidad y no sustituyen las fichas ESP originales. Se conservan los códigos EDU e ILA disponibles en los documentos de diseño previos [9]. Las reglas adicionales, como cancelación lógica y relación asistencial, requieren validación del usuario de negocio antes de producción.

### 7.3 Atributos de calidad y criterios de aceptación

| Atributo | Criterio verificable | Estado |

| --- | --- | --- |

| Autorización | Administrador y paciente reciben 403 al consultar contenido clínico | Verificado en API |

| Integridad de citas | Una creación y N−1 conflictos ante reserva concurrente de la misma franja | Verificado con N=2, 10 y 20 en SQLite |

| Conservación | Corregir una sesión conserva el contenido anterior y eleva la versión | Verificado en API |

| Persistencia | Una reserva confirmada puede leerse mediante otra conexión | Verificado en API |

| Recuperación | Una copia SQLite restaurada supera integrity_check y conserva la cita | Verificado a nivel de prueba |

| Rendimiento objetivo | p95 ≤ 2 s en carga representativa y entorno definido | Meta pendiente; experimento local no prueba este SLA |

| Despliegue seguro | HTTPS y MySQL en red privada | Objetivo no desplegado |

| Disponibilidad | RPO ≤ 24 h y RTO ≤ 4 h | Metas propuestas, sin validación operacional |

### 7.4 Vista lógica y modelo de datos

El dominio relaciona usuarios con perfiles de acceso, pacientes con su relación asistencial, citas con paciente y psicólogo y sesiones con sus revisiones. Los servicios de aplicación coordinan las operaciones. Agenda y Reporte son consultas derivadas, por lo que no se duplican en tablas independientes.

![Figura AF02. Elementos del dominio y sus relaciones](diagrams/AF02_dominio.svg)

| Tabla del prototipo | Claves y restricciones | Responsabilidad |

| --- | --- | --- |

| users | PK id; UNIQUE email; rol controlado; contraseña con hash | Identidad y rol |

| patients y assigned | Documento único; FK de cuenta opcional; asociación paciente–psicólogo | Ficha y relación asistencial |

| schedules | FK psicólogo; día semanal; intervalo | Disponibilidad de atención |

| appointments | FK paciente y psicólogo; versión y estado | Reservas y cancelaciones |

| sessions y revisions | FK de paciente, autor y sesión; versiones | Atenciones y contenido anterior conservado |

| audit | Actor, acción, identificador y fecha | Trazabilidad sin duplicar contenido clínico |

Se habilitan claves foráneas y se usa SQL parametrizado. La contraseña se almacena con sal y PBKDF2-HMAC-SHA256. Las cuentas de demostración son públicas y conocidas; el prototipo solo se ofrece en loopback y con información ficticia.

### 7.5 Vista de procesos y concurrencia

Una petición de reserva autentica al actor, valida alcance, comprueba el intervalo y abre una transacción de escritura. En SQLite, BEGIN IMMEDIATE obtiene el bloqueo de escritor antes de consultar disponibilidad. Tras verificar horarios y solapamientos se inserta o actualiza la cita y se confirma la transacción. El servidor responde 201 únicamente después del COMMIT; los conflictos generan 409 y ROLLBACK.

Dos intervalos se solapan si inicioExistente < finNuevo y finExistente > inicioNuevo. Se utilizan intervalos [inicio, fin), por lo que una cita que termina a las 09:45 puede preceder a otra que inicia a las 09:45. Las canceladas no ocupan disponibilidad. La reprogramación mantiene el identificador y verifica la versión actual.

![Figura AF03. Sincronización de reservas simultáneas](diagrams/AF03_concurrencia.svg)

El diseño MySQL usa SELECT ... FOR UPDATE sobre una fila estable del psicólogo y relectura de horarios y citas dentro de la misma transacción. Todos los escritores deben seguir ese protocolo; cuando se afectan varios psicólogos, el orden de bloqueo debe ser consistente [3], [4]. Ese mecanismo no se ha ejecutado contra MySQL en esta entrega.

Para corregir una sesión, la API verifica la relación asistencial y la versión. En una transacción inserta la revisión anterior y actualiza el contenido y la versión. Un cliente con versión obsoleta recibe 409. La operación DELETE de sesiones se rechaza. No se registra contenido clínico en la tabla de auditoría.

### 7.6 Vista física y despliegue

![Figura AF04. Despliegue objetivo y variante ejecutable](diagrams/AF04_despliegue.svg)

| Entorno | Componentes y comunicación | Estado |

| --- | --- | --- |

| Arquitectura objetivo | Navegador Angular → HTTPS 443 → API → MySQL 3306 privado; copias independientes | Diseño, no desplegado |

| Prototipo funcional | Navegador → HTTP 127.0.0.1:8000 → Python → SQLite local | Implementado y probado |

| Respaldo del prototipo | backup.py usa conexión SQLite.backup hacia archivo de destino | Implementado; restauración en prueba |

| Escalabilidad futura | Varias instancias API detrás de proxy; DB central y sesión compartida | Pendiente de implementación |

El puerto MySQL 3306 corresponde al servicio de datos objetivo [5]. El prototipo no expone MySQL, TLS ni una red privada real: escucha solo en 127.0.0.1. Una copia de seguridad local no constituye alta disponibilidad ni satisface por sí sola las metas de recuperación del despliegue objetivo.

### 7.7 Contratos de la API implementada

| Método y ruta | Uso | Permiso |

| --- | --- | --- |

| POST /api/login; POST /api/logout | Inicio y cierre de sesión | Cuenta de demostración |

| GET /api/patients; POST /api/patients | Listar ficha y registrar paciente | Lectura por alcance; alta por administrador |

| GET/POST /api/appointments | Consulta y reserva | Roles autorizados y alcance propio |

| PATCH /api/appointments/{id} | Reprogramar o cancelar con versión | Administrador o psicólogo de la cita |

| GET /api/history/{patientId} | Historia, sesiones y revisiones | Psicólogo asignado |

| POST /api/sessions; PATCH /api/sessions/{id} | Registrar y corregir con motivo y versión | Psicólogo asignado |

| GET /api/schedules; PATCH /api/schedules/{id} | Disponibilidad y actualización compatible | Consulta autenticada; escritura por alcance |

| GET /api/reports?from=...&to=... | Conteo de citas confirmadas por profesional | Administrador |

Los estados de respuesta distinguen 400 para datos inválidos, 401 para ausencia de sesión, 403 para denegación, 404 para recurso inexistente, 409 para conflicto y 503 para indisponibilidad de SQLite. Las cookies son HttpOnly y SameSite=Strict; la sesión expira a la hora. No se presenta esta configuración local como una solución de autenticación productiva.

### 7.8 Pruebas ejecutadas

Se ejecutaron 38 pruebas automatizadas en Python 3.12.16 sobre Linux: 16 del modelo de reglas en memoria y 22 contra una API HTTP con bases SQLite temporales. El registro final evidence/tests.txt contiene los nombres, resultados y tiempo total. Los archivos temporales de prueba no alteran los datos que el usuario registre al ejecutar el programa.

| Grupo | Casos verificables | Resultado |

| --- | --- | --- |

| Modelo de reglas | Intervalos, solapamiento, adyacencia, alcance, concurrencia, idempotencia, versiones y conservación | 16 correctas |

| Acceso HTTP | Inicio requerido, credenciales erróneas, consulta clínica denegada a administrador y paciente, cierre de sesión | Correctas |

| Pacientes | Alta, duplicidad de documento, rechazo de alta por paciente y listado propio | Correctas |

| Citas | Persistencia, solapamiento, adyacencia, intervalo inválido, alcance propio y 20 peticiones simultáneas | Correctas |

| Clínica | Corrección con revisión, rechazo de versión obsoleta y prohibición de eliminación | Correctas |

| Administración | Reporte por rol, cambio de horario incompatible y reprogramación/cancelación | Correctas |

| Respaldo | Copia, apertura de base restaurada e integrity_check=ok | Correcta |

Comando de reproducción desde la raíz del repositorio: python -m unittest discover -s 03_Pruebas_y_Experimentos/tests -v. La integración HTTP usa un servidor real en loopback y lee la persistencia SQLite. No se ha ejecutado automatización de navegador gráfico: se verificó la sintaxis JavaScript, y el guion manual para navegación y capturas se conserva en 02_Informe_Tecnico/DEMO.md. Las maquetas no se presentan como capturas de esa prueba manual.

### 7.9 Experimentos y análisis de resultados

EX-01 compara un modelo deliberadamente inseguro con otro sincronizado. La barrera del experimento obliga a todas las peticiones inseguras a leer la franja vacía antes de escribir. Por eso el resultado ilustra una condición de carrera controlada y no una frecuencia de fallo observada en producción.

| Peticiones | Sin sincronización: aceptadas | Con sincronización: aceptadas | Reservas extra con protección |

| --- | --- | --- | --- |

| 2 | 2 | 1 | 0 |

| 10 | 10 | 1 | 0 |

| 20 | 20 | 1 | 0 |

EX-02 envía peticiones HTTP simultáneas al prototipo y verifica el resultado de las transacciones SQLite. Cada grupo comienza con la tabla de citas vacía y usa exactamente la misma franja. Se registran códigos de respuesta y número de filas persistidas.

| Solicitudes | HTTP 201 | HTTP 409 | Filas guardadas | p95 local ms |

| --- | --- | --- | --- | --- |

| 2 | 1 | 1 | 1 | 3.15 |

| 10 | 1 | 9 | 1 | 26.25 |

| 20 | 1 | 19 | 1 | 52.08 |

En los tres grupos se confirmó una sola cita y se rechazaron las demás por conflicto. Los tiempos incluyen las condiciones de este proceso local; no validan el SLA propuesto, MySQL ni el rendimiento de una red real. La concurrencia SQLite serializa globalmente escritores, lo que reduce paralelismo respecto de un diseño por fila.

Durante una ejecución inicial del experimento HTTP se observó un reinicio de conexión con una ráfaga de solicitudes. Se amplió a 64 la cola de solicitudes del servidor de demostración y se repitieron las 38 pruebas y los tres grupos del experimento. Los registros incluidos corresponden a la ejecución final verificada.

Reproducción: python 03_Pruebas_y_Experimentos/experiments/run.py y python 03_Pruebas_y_Experimentos/experiments/api_concurrency.py. EX-03 consiste en la prueba de respaldo y restauración test_api_20_backup_restore: comprueba integridad y presencia de una reserva en la copia; no mide RTO ni RPO operacionales.

### 7.10 Modelo de navegación y mockups

Los diseños separan la navegación del administrador, psicólogo y paciente. El administrador gestiona fichas y reportes administrativos; el psicólogo accede a pacientes asignados y sesiones; el paciente consulta y registra sus citas. La restricción se aplica en la API y no depende solo de ocultar opciones del menú.

![Figura AF05. Navegación por roles](diagrams/AF05_navegacion.svg)

| Mockup | Objetivo | Correspondencia funcional |

| --- | --- | --- |

| M01 Acceso | Identificar al usuario | Formulario conectado a /api/login en el prototipo |

| M02 Resumen | Presentar actividad visible por rol | Indicadores calculados desde citas y pacientes autorizados |

| M03 Citas | Consultar agenda y acciones | Reservar, reprogramar y cancelar según rol |

| M04 Pacientes | Gestionar fichas | Alta por administrador y consulta por alcance |

| M05 Historia | Registrar y revisar atenciones | Sesiones y revisiones por psicólogo autorizado |

| M06 Reportes | Presentar agregados | Conteo por profesional y rango |

| M07 Reserva | Definir campos y recuperación ante conflicto | Formulario de paciente, profesional e intervalo |

Los SVG son editables y las imágenes PNG facilitan su incorporación a la documentación. 04_Mockups/index.html permite explorar el diseño sin servidor; 01_Repositorio_y_Prototipo/web/index.html corresponde a la aplicación funcional conectada a la API. Sus datos y valores pueden variar respecto de las maquetas. No se confunden las imágenes de diseño con evidencias de ejecución real.

### Mockups de acceso y resumen

![Mockup M01. Acceso](../04_Mockups/screens/M01_acceso.svg)

![Mockup M02. Resumen](../04_Mockups/screens/M02_resumen.svg)

### Mockups de agenda y reserva

![Mockup M03. Citas](../04_Mockups/screens/M03_citas.svg)

![Mockup M07. Reserva](../04_Mockups/screens/M07_reserva.svg)

### Mockups de pacientes e historia clínica

![Mockup M04. Pacientes](../04_Mockups/screens/M04_pacientes.svg)

![Mockup M05. Historia](../04_Mockups/screens/M05_historia.svg)

### Mockup de reportes

![Mockup M06. Reportes administrativos](../04_Mockups/screens/M06_reportes.svg)

### 7.11 Repositorio e instrucciones de ejecución

Repositorio: https://github.com/JeremyCruzGallegos/DAS. La rama principal incluye las fuentes, la documentación, los diseños y los registros reproducibles. No se incluyen bases con información clínica, archivos de contraseñas privadas ni directorios de dependencias.

| Directorio o archivo | Contenido |

| --- | --- |

| app.py; web/ | Servidor funcional y frontend conectado a la API |

| tests/ | Pruebas del modelo y de integración HTTP |

| experiments/; evidence/ | Experimentos y registros de resultados |

| docs/ | Informe técnico Markdown, guion y limitaciones |

| 02_Informe_Tecnico/diagrams/ | Diagramas propios PNG y SVG |

| mockups/ | Diseños editables y navegación de referencia |

| backup.py | Copia consistente de la base SQLite |

| .github/workflows/tests.yml | Configuración para ejecutar pruebas al publicar cambios |

Requisitos: Python 3.10 o posterior y Git. No requiere instalar paquetes Python, Angular ni MySQL. En Windows puede utilizarse py -3 en lugar de python; en Linux, python3.

1. git clone https://github.com/JeremyCruzGallegos/DAS.git
2. cd DAS
3. python app.py
4. Abrir http://127.0.0.1:8000 en el navegador.

| Rol | Correo | Clave de demostración |

| --- | --- | --- |

| Administrador | admin@demo.test | AdminDemo123! |

| Psicólogo | psicologo@demo.test | PsicoDemo123! |

| Paciente | paciente@demo.test | PacienteDemo123! |

La base se crea automáticamente en data/clinic.db. Mantener la consola abierta mientras se usa la aplicación. Si el puerto está ocupado, ejecutar python app.py --port 8001. Para copia consistente: python 01_Repositorio_y_Prototipo/backup.py copias/demo.db. El archivo de datos y las copias están excluidos de Git.

### 7.12 Guion de demostración

Ingresar como administrador y registrar un paciente ficticio. Reservar una franja de atención y repetirla para observar el rechazo de conflicto. Ingresar como psicólogo, registrar una sesión y corregirla con motivo para mostrar la revisión anterior. Ingresar como paciente para comprobar el alcance de sus citas. Finalmente, ejecutar las pruebas y el experimento HTTP y mostrar los archivos de evidencia. El guion detallado para capturas se encuentra en 02_Informe_Tecnico/DEMO.md.

## 8 Conclusiones

### 8.1 Del marco conceptual

La integración de estructura, procesos y despliegue permite relacionar cada regla con componentes y verificaciones concretas. La arquitectura modular aporta una organización comprensible para implementar el prototipo y conservar coherencia al incorporar nuevas funciones.

### 8.2 Del producto

Se entrega un prototipo local con acceso por roles, persistencia real, gestión de pacientes, citas, horarios, sesiones y reportes. Las 38 pruebas y los experimentos aportan evidencia reproducible sobre el alcance implementado. La protección de reservas y el historial de correcciones se verificaron en SQLite; su traslado al diseño Angular/MySQL requiere implementación y pruebas específicas.

## 9 Observaciones y limitaciones

La aplicación es un prototipo académico local y utiliza cuentas conocidas y datos ficticios. No implementa TLS, alta disponibilidad, recuperación de contraseña, gestión completa de cuentas o diagnósticos. Los objetivos RPO/RTO y el rendimiento bajo carga representativa permanecen pendientes de validación.

La idempotencia se demuestra en el modelo de reglas, pero la API HTTP no implementa todavía claves de solicitud; un reenvío idéntico de reserva recibe conflicto si la franja ya está ocupada. El tratamiento de reintentos tras pérdida de conexión debe completarse antes de un despliegue real.

La navegación manual en un navegador gráfico y las capturas del programa en ejecución están descritas como verificación pendiente. Las imágenes de este informe son mockups. No se declara ejecutada una prueba de navegador que no haya podido verificarse.

La búsqueda FAISS y los modelos de embeddings no forman parte de las funciones ni experimentos entregados. Su inclusión requeriría requisitos, datos autorizados y una evaluación independiente; se retiró la referencia aislada de la versión anterior para mantener el alcance coherente.

## 10 Bibliografía

[1] P. Kruchten, “Architectural Blueprints—The 4+1 View Model of Software Architecture,” IEEE Software, vol. 12, no. 6, pp. 42–50, nov. 1995.

[2] Object Management Group, “Unified Modeling Language, version 2.5.1,” 2017. https://www.omg.org/spec/UML/2.5.1.

[3] Oracle, “Locking Reads,” MySQL 8.4 Reference Manual. https://dev.mysql.com/doc/refman/8.4/en/innodb-locking-reads.html.

[4] Oracle, “How to Minimize and Handle Deadlocks,” MySQL 8.4 Reference Manual. https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlocks-handling.html.

[5] Oracle, “Connecting to the MySQL Server Using Command Options,” MySQL 8.4 Reference Manual. https://dev.mysql.com/doc/refman/8.4/en/connecting.html.

[6] Angular, “Anatomy of Components,” documentación oficial. https://angular.dev/guide/components.

[7] OWASP Foundation, “Application Security Verification Standard,” versión 5.0.0, 2025. https://asvs.owasp.org/.

[8] SQLite, “Transactions.” https://www.sqlite.org/lang_transaction.html.

[9] J. J. Cruz Gallegos, “Modelo conceptual,” “Artefactos de diseño” y “Vistas lógica, de procesos y física del Sistema de la Clínica Psicológica Salud Emocional,” documentos académicos, 2026.

## 11 Anexos y verificación de entregables

| Entregable | Cómo verificarlo | Ubicación |

| --- | --- | --- |

| Git | Abrir repositorio, inspeccionar fuentes e historial | JeremyCruzGallegos/DAS |

| Informe | Revisar alcance, vistas, decisiones, resultados y limitaciones | Word en Drive y 02_Informe_Tecnico/INFORME_TECNICO.md |

| Pruebas | Ejecutar 38 casos y contrastar registros | tests/ y evidence/tests.txt |

| Experimentos | Repetir grupos de 2, 10 y 20 solicitudes | experiments/ y evidence/*.json |

| Mockups | Abrir navegación y editar SVG | 04_Mockups/index.html y 04_Mockups/screens/ |

| Prototipo | Ejecutar servidor y demostrar los tres roles | app.py y 02_Informe_Tecnico/DEMO.md |

La aceptación académica y las políticas reales de conservación y autorización corresponden a la revisión del docente y del responsable de la clínica. La entrega permite demostrar diseño y funciones sin atribuir resultados a componentes no implementados.