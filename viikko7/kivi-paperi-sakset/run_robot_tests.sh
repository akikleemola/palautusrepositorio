#!/usr/bin/env bash

set -u
cd "$(dirname "$0")"

uv run python src/web.py &
server_pid=$!

cleanup() {
  local exit_code=$?
  trap - EXIT
  if kill -0 "$server_pid" 2>/dev/null; then
    kill "$server_pid" 2>/dev/null || true
  fi
  wait "$server_pid" 2>/dev/null || true
  exit "$exit_code"
}
trap cleanup EXIT

server_ready=0
for ((attempt = 0; attempt < 30; attempt++)); do
  if curl --silent --fail http://127.0.0.1:5000/ >/dev/null; then
    server_ready=1
    break
  fi
  if ! kill -0 "$server_pid" 2>/dev/null; then
    wait "$server_pid"
    server_exit_code=$?
    echo "Testipalvelin ei käynnistynyt." >&2
    if [[ $server_exit_code -eq 0 ]]; then
      exit 1
    fi
    exit "$server_exit_code"
  fi
  sleep 1
done

if [[ $server_ready -ne 1 ]]; then
  echo "Testipalvelin ei vastannut 30 sekunnissa." >&2
  exit 1
fi

uv run robot tests
test_exit_code=$?
exit "$test_exit_code"
