#!/usr/bin/env bash
# Verification runner for the HoDeLab handoff package v1.
#
# Usage:   bash run_all.sh [quick|full]      (default: quick)
#   quick  : about 4 minutes. Phase Y arithmetic, AE invariants, AD denominators, the G32 character
#            and 51-supplier checks, the G34 finite data (AH) and the G34 84-supplier identity (AI).
#   full   : about 45 minutes. Adds the AF G32 discriminant/rank check, the AF eightfold check, the exact
#            dimension 35 for Silaev's twelve families, the O1 stabilizer search, and the whole
#            splitness-boundary pipeline (GAP scans, braid orbits, ac2-disc classes, summary).
#
# Requirements: bash, python3 (tested with 3.9.6) with python-flint (0.6.0), a C compiler (cc), and
# GAP 4.14.0. Set GAP=/path/to/gap; the default is ~/opt/gap-4.14.0/gap. Three Python scripts call GAP
# themselves at the hard-coded path ~/opt/gap-4.14.0/gap (ah1-g34-check.py, ai1-g34-84suppliers.py, and
# indirectly ai0-g34-o1.py through ah1).
#
# The script copies ./research to a fresh temporary directory and runs every command there, from that
# directory as the "repository root". This is the layout the scripts expect. Each output is compared by
# SHA-256 with expected.sha256, which holds the hashes of the outputs committed in the source repository.
# Steps marked EXIT-ONLY have no committed output, or print environment-dependent lines; for those only the
# exit status (and hence every assert) is checked.
set -u
MODE="${1:-quick}"
case "$MODE" in quick|full) ;; *) echo "usage: bash run_all.sh [quick|full]" >&2; exit 2;; esac
HERE="$(cd "$(dirname "$0")" && pwd)"
GAP="${GAP:-$HOME/opt/gap-4.14.0/gap}"
WORK="$(mktemp -d "${TMPDIR:-/tmp}/hodelab-handoff.XXXXXX")"
cp -R "$HERE/research" "$WORK/"
cd "$WORK"
E=research/experiments
PASS=0; FAIL=0; FAILED=""

expected_hash() { awk -v p="$1" '$2==p {print $1}' "$HERE/expected.sha256"; }

# step NAME OUTPUT|- COMMAND...   (OUTPUT "-" means EXIT-ONLY)
step() {
  local name="$1" out="$2"; shift 2
  local t0=$SECONDS rc
  "$@"; rc=$?
  local dt=$((SECONDS - t0)) verdict
  if [ $rc -ne 0 ]; then
    verdict="FAIL (exit $rc)"
  elif [ "$out" = "-" ]; then
    verdict="PASS (exit 0; EXIT-ONLY)"
  else
    local want got
    want="$(expected_hash "$out")"
    got="$(shasum -a 256 "$out" | cut -d' ' -f1)"
    if [ -z "$want" ]; then verdict="FAIL (no expected hash for $out)"
    elif [ "$want" = "$got" ]; then verdict="PASS (sha256 matches)"
    else verdict="FAIL (sha256 differs for $out)"; fi
  fi
  case "$verdict" in PASS*) PASS=$((PASS+1));; *) FAIL=$((FAIL+1)); FAILED="$FAILED $name";; esac
  printf '%-34s %5ss  %s\n' "$name" "$dt" "$verdict"
}

pyfences() {  # run the python fences of a Phase Y experiment record as one script
  awk '/^```python/{f=1;next}/^```/{f=0}f' "$1" > "$1.py" && python3 "$1.py" > "$1.run.out"
}
gaprun() { "$GAP" -q -b "$@" < /dev/null; }

echo "HoDeLab handoff v1 verification, mode=$MODE, workdir=$WORK"
# ---------------------------------------------------------------- quick
step "Y arithmetic (y-arithmetic.md)"   -  pyfences $E/y-arithmetic.md
step "Y counts (y-counts.md)"           -  pyfences $E/y-counts.md
step "Y endpoint model (y-model.md)"    -  pyfences $E/y-model.md
step "AE1 invariants"        $E/ae1-invariants.out   sh -c "python3 $E/ae1-invariants.py > $E/ae1-invariants.out"
step "AE3 structure"         $E/ae3-structure.out    sh -c "python3 $E/ae3-structure.py > $E/ae3-structure.out"
step "AD1 denominators (GAP)" $E/gap/ad1c-denominators.out sh -c "\"$GAP\" -q -b $E/gap/ad1c-denominators.g < /dev/null > $E/gap/ad1c-denominators.out 2> $E/gap/ad1c-denominators.err"
step "AG2 G32 characters (GAP)" $E/ag2-severn-chars.out sh -c "\"$GAP\" -q -b $E/ag2-severn-chars.g < /dev/null > $E/ag2-severn-chars.out 2> $E/ag2-severn-chars.err"
if [ -e /tmp/severn.txt ] && [ -e /tmp/ag/g32cert ]; then T_OUT=$E/ag2-severn-table.out; else T_OUT=-; fi
step "AG2 G32 table (51 rows)" "$T_OUT"               sh -c "python3 $E/ag2-severn-table.py > $E/ag2-severn-table.out"
step "AG2 G32 rows (GAP)"    $E/ag2-severn-rows.out  sh -c "\"$GAP\" -q -b $E/ag2-severn-rows.g < /dev/null > $E/ag2-severn-rows.out 2> $E/ag2-severn-rows.err"
step "AG2 G32 match"         $E/ag2-severn-match.out sh -c "python3 $E/ag2-severn-match.py > $E/ag2-severn-match.out"
step "AH1 G34 finite data"   $E/ah1-g34-check.out    sh -c "python3 $E/ah1-g34-check.py > $E/ah1-g34-check.out"
if [ -e /tmp/ai-w2c/cert.zip ]; then S_OUT=$E/ai1-g34-84suppliers.out; else S_OUT=-; fi
step "AI1 G34 84 suppliers"  "$S_OUT"                 sh -c "python3 $E/ai1-g34-84suppliers.py > $E/ai1-g34-84suppliers.out"
# ---------------------------------------------------------------- full
if [ "$MODE" = full ]; then
  step "AF2 G32 class and rank" $E/af2-severn-g32.out sh -c "python3 $E/af2-severn-g32.py > $E/af2-severn-g32.out"
  step "AF3 eightfold check"   -                       sh -c "python3 $E/af3-eightfold-check.py > $E/af3-eightfold-check.run.out"
  step "AG2 Silaev dim 35"     $E/ag2-silaev-dim35.out sh -c "python3 $E/ag2-silaev-dim35.py > $E/ag2-silaev-dim35.out"
  step "AI0 G34 O1 search"     $E/ai0-g34-o1.out       sh -c "python3 $E/ai0-g34-o1.py > $E/ai0-g34-o1.out"
  # splitness boundary (Part II of the paper)
  step "AD1 scan Q(sqrt-7) (GAP)" $E/gap/ad1c-scan-1.out sh -c "\"$GAP\" -q -b -c 'FIELDNO := 1;' $E/gap/ad1c-scan.g < /dev/null > $E/gap/ad1c-scan-1.out 2> /dev/null"
  step "AD1 scan Q(sqrt-2) (GAP)" $E/gap/ad1c-scan-2.out sh -c "\"$GAP\" -q -b -c 'FIELDNO := 2;' $E/gap/ad1c-scan.g < /dev/null > $E/gap/ad1c-scan-2.out 2> /dev/null"
  step "AD1 braid orbits (Python)" $E/ad1c-braid.out sh -c "python3 $E/ad1c-braid.py $E/gap/ad1c-scan-1.txt '126,8' '168,11' '168,20' '21,1' '42,2' > $E/ad1c-braid.out"
  step "AD1 braid engine build"   -                    cc -O2 -o /tmp/ad1c-braid $E/ad1c-braid.c
  step "AD1 braid orbits (C)"     $E/ad1c-braid-c.out  sh -c "python3 $E/ad1c-braid.py --engine c --out $E/ad1c-components-c.txt $E/gap/ad1c-scan-1.txt '126,8' '168,11' '168,20' '21,1' '42,2' '168,42' > $E/ad1c-braid-c.out"
  step "AD1 classes Q(sqrt-7) data" $E/ad1c-disc-1.out sh -c "python3 $E/ac2-disc.py $E/gap/ad1c-scan-1.txt > $E/ad1c-disc-1.out"
  step "AD1 classes Q(sqrt-2) data" $E/ad1c-disc-2.out sh -c "python3 $E/ac2-disc.py $E/gap/ad1c-scan-2.txt > $E/ad1c-disc-2.out"
  step "AD1 classes orbits (Py)"  $E/ad1c-disc-components.out   sh -c "python3 $E/ac2-disc.py $E/ad1c-components.txt > $E/ad1c-disc-components.out"
  step "AD1 classes orbits (C)"   $E/ad1c-disc-components-c.out sh -c "python3 $E/ac2-disc.py $E/ad1c-components-c.txt > $E/ad1c-disc-components-c.out"
  step "AD1 summary table"        $E/ad1c-summary.out  sh -c "python3 $E/ad1c-summary.py > $E/ad1c-summary.out"
fi
echo "----"
echo "PASS $PASS  FAIL $FAIL${FAILED:+  failed:$FAILED}"
echo "workdir kept at $WORK"
[ "$FAIL" -eq 0 ]
