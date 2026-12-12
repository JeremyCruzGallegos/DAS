"""Copia consistente de SQLite del prototipo, sin copiar el archivo en caliente."""
import argparse,sqlite3
from pathlib import Path
import app
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('destination');args=p.parse_args();dest=Path(args.destination);dest.parent.mkdir(parents=True,exist_ok=True)
 with app.connect() as source,sqlite3.connect(dest) as target:source.backup(target)
 print('Copia creada:',dest)
