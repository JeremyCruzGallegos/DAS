# Servidor Python y opciones de ejecución

El repositorio contiene las fuentes y la configuración. El enlace del repositorio permite revisar la entrega; para usar la aplicación debe existir un proceso Python ejecutándose.

## Local

Desde la raíz: `python app.py`. Abre http://127.0.0.1:8000.

| Variable u opción | Predeterminado | Uso |
|---|---|---|
| `--host` o `CLINIC_HOST` | `127.0.0.1` | Interfaz de escucha; contenedores usan `0.0.0.0` |
| `--port` o `PORT` | `8000` | Puerto del servidor |
| `CLINIC_DB` | `01_Repositorio_y_Prototipo/data/clinic.db` | Ruta del archivo SQLite |
| `GET /api/health` | Sin sesión | Devuelve `{"status":"ok"}` para verificar arranque |

## GitHub Codespaces, sin instalación local

1. Abre el repositorio en GitHub.
2. En **Code → Codespaces**, crea un Codespace sobre `main`.
3. La configuración `.devcontainer` inicia el servidor y reenvía el puerto 8000.
4. En **Ports**, abre el puerto 8000 en el navegador. Si el inicio automático no se ejecuta, usa `python app.py --host 0.0.0.0` en la terminal.
5. Para una revisión compartida, el propietario puede cambiar la visibilidad del puerto y copiar el enlace generado. El acceso se realiza desde el navegador; la visibilidad y el acceso dependen de las políticas de la cuenta.
6. Detén el Codespace al terminar. El servicio no está disponible mientras el entorno está detenido y no constituye alojamiento permanente. Su consumo depende del plan y cuotas de GitHub.

No se ha creado un Codespace ni contratado un servicio como parte de la organización del repositorio.

## Docker

Desde la raíz del repositorio:

```bash
docker compose up --build -d
```

Abre http://127.0.0.1:8000. El volumen `clinic_data` conserva SQLite al recrear el contenedor.

```bash
docker compose logs -f
docker compose down
```

`docker compose down -v` elimina los datos del volumen; no es necesario para detener el servidor.

## Servidor externo

Puede construirse la misma imagen Docker o ejecutar `python app.py --host 0.0.0.0` con el `PORT` asignado por el proveedor. Configura un disco persistente y `CLINIC_DB` sobre ese disco; sin persistencia, un reinicio puede perder las reservas.

Publica mediante un proxy HTTPS que preserve la cabecera `Host`. La aplicación verifica `Origin` contra el host de la petición. El endpoint de salud es `/api/health`.

Las cuentas del prototipo son conocidas y los datos deben ser ficticios. Esta configuración no implementa endurecimiento productivo, alta disponibilidad ni autenticación institucional.

## Respaldo

```bash
python 01_Repositorio_y_Prototipo/backup.py copias/demo.db
```

La copia se obtiene mediante la API de respaldo de SQLite. No incluyas bases operativas ni copias en Git.
