"""Lanzador desde la raíz del repositorio."""
import runpy
from pathlib import Path
runpy.run_path(str(Path(__file__).resolve().parent/'01_Repositorio_y_Prototipo/app.py'),run_name='__main__')
