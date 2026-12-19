#!/usr/bin/env bash
# Starts Appium, waits until it answers, runs the tests, then stops Appium so CI can finish.
set -u
appium --log appium.log &
APPIUM_PID=$!
for _ in $(seq 1 30); do
  curl -s http://127.0.0.1:4723/status > /dev/null && break
  sleep 1
done
pytest --reruns 1 "$@"
STATUS=$?
kill "$APPIUM_PID" 2>/dev/null || true
exit "$STATUS"
