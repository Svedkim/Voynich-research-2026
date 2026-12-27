#!/bin/bash
# memory sampler for Study #2 Phase A; logs every 30 s
out=/workspace/voynich-study2-prep/run_phaseA_2026-12-25/memory_samples.log
while true; do
  ts=$(date '+%F %T')
  avail=$(awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo)
  tree=$(ps -eo pid,rss,cmd | awk '/s2_run_study02|multiprocessing/ && !/awk/ {s+=$2; n++} END {printf "%d procs %d MB", n, s/1024}')
  peak=$(ps -eo rss,cmd | awk '/s2_run_study02|multiprocessing/ && !/awk/ {if ($1>m) m=$1} END {printf "%d", m/1024}')
  echo "$ts avail_MB=$avail run: $tree max_single_proc_MB=$peak" >> "$out"
  if ! pgrep -f "s2_run_study02.py --phase A" >/dev/null; then echo "$ts runner not running; sampler exit" >> "$out"; exit 0; fi
  sleep 30
done
