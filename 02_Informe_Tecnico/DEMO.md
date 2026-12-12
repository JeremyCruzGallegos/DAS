# Prueba manual y capturas de la demostración

Ejecuta `python app.py` y abre http://127.0.0.1:8000. No se requiere conexión a internet para utilizar el prototipo.

1. **Acceso:** captura el formulario y las tres cuentas de demostración.
2. **Alta:** como administrador registra un paciente ficticio con documento no repetido. Captura su aparición en la tabla.
3. **Reserva:** crea una cita dentro del horario. Captura el resultado persistido. Recarga para comprobar que se conserva.
4. **Conflicto:** intenta otra cita que se solape. Captura el mensaje «La franja ya está ocupada».
5. **Reprogramación:** cambia fecha/hora de una cita. Comprueba que mantiene su identificador. Cancélala y verifica el estado.
6. **Clínica:** como psicólogo, abre un paciente asignado, registra una sesión, corrígela indicando motivo y captura ambas versiones.
7. **Acceso restringido:** como paciente, comprueba que no aparecen historias clínicas ni reportes y que solo ve sus citas.
8. **Pruebas:** ejecuta `python -m unittest discover -s 03_Pruebas_y_Experimentos/tests -v` y captura el resultado.
9. **Experimento:** ejecuta `python 03_Pruebas_y_Experimentos/experiments/api_concurrency.py`; comprueba una creación y N−1 conflictos en cada grupo.
10. **Respaldo:** ejecuta `python 01_Repositorio_y_Prototipo/backup.py copias/demo.db`. Las pruebas de restauración están en `test_api_20_backup_restore`.

Estas capturas deben tomarse del programa ejecutándose; las imágenes en `04_Mockups/screens/` son maquetas de diseño, no evidencias de una sesión real.
