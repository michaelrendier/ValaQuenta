#!/bin/bash
# Serve the derivation_chain gallery on loopback only. Stop it with TaskStop or kill of the printed PID.
PORT=${1:-8801}; ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
curl -s -o /dev/null "http://127.0.0.1:$PORT/gallery/derivation_chain/index.html" || { nohup python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$ROOT" >/dev/null 2>&1 & sleep 1; }
xdg-open "http://127.0.0.1:$PORT/gallery/derivation_chain/index.html" >/dev/null 2>&1
