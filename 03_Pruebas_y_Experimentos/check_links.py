"""Comprueba que enlaces Markdown e imágenes relativos existan en la entrega."""
from pathlib import Path
from urllib.parse import unquote
import re
root=Path(__file__).resolve().parents[1];missing=[];checked=0
for file in root.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',file.read_text()):
        if link.startswith(('https://','http://','#','mailto:')):continue
        path=unquote(link.split('#')[0])
        if path:
            checked+=1
            if not (file.parent/path).exists():missing.append(f'{file.relative_to(root)}: {link}')
if missing:raise SystemExit('\n'.join(missing))
print(f'OK: {checked} enlaces locales e imágenes verificados')
