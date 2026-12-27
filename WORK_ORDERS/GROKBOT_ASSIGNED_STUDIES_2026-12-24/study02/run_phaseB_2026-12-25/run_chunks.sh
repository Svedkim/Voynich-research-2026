#!/bin/bash
# Orchestrates Study #2 Phase B chunks in the recorded order (PHASE_B_DECISION_2026-12-25.md).
# Does not modify any study code. One attempt per chunk.
cd /workspace/voynich-study2-prep
R=run_phaseB_2026-12-25
START=$(date +%s)
date '+%F %T %Z' > $R/START_TIME.txt
echo $START > $R/START_EPOCH.txt
CAP=$((START + 86400))
for d in $R/chunks/*/; do
  d=${d%/}; name=$(basename $d); fam=${name#*_}
  now=$(date +%s)
  if [ $now -ge $CAP ]; then echo "$(date '+%F %T %Z') CAP REACHED before $name; not started" >> $R/chunks_status.log; break; fi
  echo "$(date '+%F %T %Z') START $name" >> $R/chunks_status.log
  STUDY02_AUTHORIZED=1 python3 addendum/scripts_v4_1/s2_run_study02.py --phase B --corpora $d/corpora --phaseA run_phaseA_2026-12-25/results_phaseA.json --out $d/results_phaseB_$fam.json --nulls 1999 --workers 6 > $d/run.log 2>&1
  rc=$?
  echo "$(date '+%F %T %Z') END $name exit=$rc" >> $R/chunks_status.log
  if [ $rc -ne 0 ]; then echo "$(date '+%F %T %Z') CRASH in $name; stopping, not patching" >> $R/chunks_status.log; break; fi
done
echo "$(date '+%F %T %Z') ORCHESTRATOR DONE" >> $R/chunks_status.log
