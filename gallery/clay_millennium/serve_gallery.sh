#!/bin/bash
# Serve the clay_millennium gallery on loopback only. Stop it with TaskStop or kill of the printed PID.
PORT=${1:-8803}; ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
curl -s -o /dev/null "http://127.0.0.1:$PORT/gallery/clay_millennium/index.html" || { nohup python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$ROOT" >/dev/null 2>&1 & sleep 1; }
xdg-open "http://127.0.0.1:$PORT/gallery/clay_millennium/index.html" >/dev/null 2>&1
