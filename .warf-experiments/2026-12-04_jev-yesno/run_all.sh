#!/usr/bin/env bash
# The yes/no run (README.md): Krita, Blender, Cataclysm-DDA in order, then one resume pass over the three (a
# project with nothing left only rebuilds its states). Stops at once on exit 2 (HTTP 402), 3 (snapshot), 4 (format)
# or 5 (token check).
cd "$(dirname "$0")" || exit 9
PY=/c/workdir/claudeVersuch/gs/cf/python.exe
for pass in first resume; do
  for n in krita blender cataclysm; do
    echo "== $pass pass: $n, $(date '+%Y-%m-%d %H:%M:%S')" | tee -a "run_$n.log"
    "$PY" run_yesno.py "$n" 2>&1 | tee -a "run_$n.log"
    code=${PIPESTATUS[0]}
    if [ "$code" -ge 2 ]; then echo "STOPPED at $n, exit $code, $(date '+%Y-%m-%d %H:%M:%S')"; exit "$code"; fi
  done
done
echo "all passes done, $(date '+%Y-%m-%d %H:%M:%S')"
