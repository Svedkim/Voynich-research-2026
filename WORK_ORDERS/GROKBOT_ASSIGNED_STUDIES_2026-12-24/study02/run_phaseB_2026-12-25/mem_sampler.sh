#!/bin/bash
# memory sampler for Study #2 Phase B; logs every 30 s
out=/workspace/voynich-study2-prep/run_phaseB_2026-12-25/memory_samples.log
while true; do
  ts=$(date '+%F %T')
  avail=$(awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo)
  tree=$(ps -eo pid,rss,cmd | awk '/s2_run_study02|multiprocessing/ && !/awk/ {s+=$2; n++} END {printf "%d procs %d MB", n, s/1024}')
  peak=$(ps -eo rss,cmd | awk '/s2_run_study02|multiprocessing/ && !/awk/ {if ($1>m) m=$1} END {printf "%d", m/1024}')
  flag=""; [ "$avail" -lt 2048 ] && flag=" LOW_MEMORY"
  echo "$ts avail_MB=$avail run: $tree max_single_proc_MB=$peak$flag" >> "$out"
  if ! pgrep -f "run_chunks.sh" >/dev/null; then echo "$ts orchestrator not running; sampler exit" >> "$out"; exit 0; fi
  sleep 30
done
