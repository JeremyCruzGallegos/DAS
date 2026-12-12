# Alcance y limitaciones

- API real y persistencia SQLite; MySQL no se ha desplegado ni probado.
- No hay implementación Angular: el frontend entregado es JavaScript directo.
- Las pruebas HTTP ejecutadas son reproducibles, pero no sustituyen una sesión manual con navegador.
- HTTP en loopback y cuentas demo conocidas: entorno local académico.
- La sincronización del prototipo se aplica a todos los escritores SQLite; no demuestra granularidad por psicólogo en MySQL.
- Idempotencia solo en el modelo experimental `src/clinic.py`; no en la API. Un segundo envío de reserva ocupada devuelve 409.
- No se implementa alta de cuentas, restablecimiento de clave ni CRUD de diagnósticos.
- La historia del prototipo se deriva de la ficha de paciente y sus sesiones; no hay una tabla independiente `historias_clinicas`.
- Reportes por fecha y psicólogo; segmentación por edad y género aún pendiente.
- Datos ficticios; conservación y autorización real de la clínica deben validarse antes de un despliegue.
