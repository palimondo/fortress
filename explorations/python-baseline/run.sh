#!/bin/bash
# Runs the scalar-Python microGPT, its checks or its timing.
#   ./run.sh            the five-step run, the quick check and the full check
#   ./run.sh run | quick | check     one of them
#   ./run.sh bench [steps] [dropped] the step's time: mean of the steps after the
#                       first `dropped` (default 320 steps, 20 dropped), with the
#                       machine lines before it
# The programs run from explorations/run-c4/src, as the Fortress and Java
# programs do, so that they read the same files by the same relative paths.
# python3 -B: no __pycache__ is written in the tree.
set -e
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
cd "$here/../run-c4/src"
P="$PY -B"

case "${1:-all}" in
  run)   $P "$here/microgpt_flat.py" ;;
  quick) $P "$here/microgpt_flat_quick.py" ;;
  check) $P "$here/microgpt_flat_check.py" ;;
  all)   $P "$here/microgpt_flat.py"; $P "$here/microgpt_flat_quick.py"; $P "$here/microgpt_flat_check.py" ;;
  bench)
    echo "# date $(date -u +%Y-%m-%dT%H:%M:%SZ) | boot $(uptime -s) | nproc $(nproc)"
    echo "# cpu '$(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2- | xargs)' (family $(grep -m1 'cpu family' /proc/cpuinfo | cut -d: -f2 | xargs), model $(grep -m1 '^model[[:space:]]*:' /proc/cpuinfo | cut -d: -f2 | xargs)) | MHz $(grep MHz /proc/cpuinfo | cut -d: -f2 | xargs)"
    echo "# $($PY --version 2>&1) ($(command -v $PY))"
    echo "# load at start: $(cat /proc/loadavg)"
    $P "$here/bench.py" "${2:-320}" "${3:-20}"
    echo "# load after: $(cat /proc/loadavg)"
    ;;
  *) echo "usage: run.sh [run|quick|check|bench [steps] [dropped]]" >&2; exit 2 ;;
esac
