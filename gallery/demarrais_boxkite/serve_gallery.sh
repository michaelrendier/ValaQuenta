#!/bin/bash
# Serve on loopback only (the repo root, so ../vq_lib resolves) and open this gallery. Stop with: pkill -f "http.server $PORT"
PORT=${1:-8797}; ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
curl -s -o /dev/null "http://127.0.0.1:$PORT/gallery/demarrais_boxkite/index.html" || { nohup python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$ROOT" >/dev/null 2>&1 & sleep 1; }
xdg-open "http://127.0.0.1:$PORT/gallery/demarrais_boxkite/index.html" >/dev/null 2>&1
