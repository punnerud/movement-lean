#!/bin/sh
# Run one small Python check locally, one at a time on this machine (the server has little memory).
#   ./local_check.sh drafts/h162_code.py small      (from analyzer/)
# Waits for the lock if another local check is running; the run is held to 700 MB and lowest priority.
cd "$(dirname "$0")" || exit 1
exec flock "$HOME/.local_check.lock" \
  systemd-run --user --scope -q -p MemoryMax=700M -p MemorySwapMax=0 \
  env PYTHONPATH="$PWD" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ../.venv/bin/python "$@"
