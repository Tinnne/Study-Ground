#!/bin/bash
set -euo pipefail

# Require a test command
if [ $# -eq 0 ]; then
    echo "Usage: $0 <test command...>" >&2
    echo "Example: $0 cargo test my_test" >&2
    exit 1
fi

# Start CPU stress in background
stress --cpu 8 &
STRESS_PID=$!
trap 'kill $STRESS_PID 2>/dev/null || true' EXIT

# Setup log file
LOGFILE="test_runs_$(date +%s).log"
echo "Logging to $LOGFILE"

# Run tests until one fails
RUN=1
while "$@" > "$LOGFILE" 2>&1; do
    echo "Run $RUN passed"
    ((RUN++))
done

# Report
echo "Test failed on run $RUN"
echo "Last 20 lines of output:"
tail -n 20 "$LOGFILE"
echo "Full log: $LOGFILE"
