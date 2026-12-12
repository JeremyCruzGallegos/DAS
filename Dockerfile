FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=8000 CLINIC_HOST=0.0.0.0 CLINIC_DB=/data/clinic.db
WORKDIR /app
RUN groupadd --gid 10001 clinic && useradd --uid 10001 --gid clinic --no-create-home clinic && mkdir /data && chown clinic:clinic /data
COPY 01_Repositorio_y_Prototipo/ /app/
USER clinic
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s CMD python -c "import os,urllib.request; urllib.request.urlopen('http://127.0.0.1:'+os.environ.get('PORT','8000')+'/api/health', timeout=3)"
CMD ["python", "app.py"]
