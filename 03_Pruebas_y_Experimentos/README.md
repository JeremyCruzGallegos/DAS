# Entregable 3 · Pruebas y experimentos

Desde la raíz del repositorio:

```bash
python -m unittest discover -s 03_Pruebas_y_Experimentos/tests -v
python 03_Pruebas_y_Experimentos/experiments/run.py
python 03_Pruebas_y_Experimentos/experiments/api_concurrency.py
```

| Evidencia | Contenido |
|---|---|
| [tests.txt](evidence/tests.txt) | Salida de pruebas después de reorganizar el proyecto |
| [Modelo controlado](evidence/experiment.json) | Carrera deliberada frente a sincronización; solo memoria |
| [API HTTP](evidence/api_experiment.json) | Solicitudes reales contra SQLite, con 2, 10 y 20 clientes |
| [tests](tests/) | Casos reproducibles de reglas e integración |
| [experiments](experiments/) | Scripts que regeneran los resultados |

La base inicial registró 38 pruebas correctas: 16 del modelo y 22 de API. Se añade comprobación del endpoint de salud y del arranque desde la raíz para verificar la nueva distribución.

La prueba de respaldo restaura una copia SQLite y comprueba `integrity_check`. No valida RTO/RPO de infraestructura real. Los tiempos del experimento son locales y no certifican capacidad productiva ni comportamiento de MySQL. La navegación en un navegador gráfico queda indicada como prueba manual, sin atribuirle capturas no obtenidas.

## Evidencia de la versión académica 4.0

Los resultados originales citados por el PDF y Word están en [evidence/entrega_v4/](evidence/entrega_v4/). La suite reorganizada actual tiene **40 pruebas correctas**, registradas en [evidence/tests.txt](evidence/tests.txt). Los JSON del nivel superior corresponden a la nueva ejecución; los tiempos pueden variar entre ejecuciones.
