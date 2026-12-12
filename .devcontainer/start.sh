#!/usr/bin/env bash
set -eu
if ! python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/api/health',timeout=1)" >/dev/null 2>&1; then
  nohup python app.py --host 0.0.0.0 --port 8000 > /tmp/salud-emocional.log 2>&1 < /dev/null &
fi
