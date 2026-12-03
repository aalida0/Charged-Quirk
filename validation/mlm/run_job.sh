#!/usr/bin/env bash
# Run from a release-configured AF login shell, not as an outer Condor job.
set -euo pipefail
DSID=${1:?Usage: run_job.sh DSID}
ROOT=${QUIRK_AF_ROOT:-$HOME/Charged-Quirk}
DATA=${QUIRK_AF_DATA:-/data/$USER/Charged-Quirk}
JOS=${QUIRK_JOS:-$ROOT/validation/mlm/JOs}
export QUIRK_UFO_ROOT=${QUIRK_UFO_ROOT:-$ROOT/models}
command -v Gen_tf.py >/dev/null
command -v condor_submit >/dev/null
command -v condor_q >/dev/null
[[ ${AtlasVersion:-} == 23.6.73 ]] || { echo "Expected AtlasVersion=23.6.73; found ${AtlasVersion:-unset}" >&2; exit 1; }
[[ -d "$JOS/$DSID" ]] || { echo "Missing JO directory $JOS/$DSID" >&2; exit 1; }
SEED=$(python3 - "$JOS/manifest.json" "$DSID" <<'PY'
import json,sys
print(next(x['seed'] for x in json.load(open(sys.argv[1])) if str(x['dsid'])==sys.argv[2]))
PY
)
WORK=$ROOT/validation/mlm/work/$DSID
DEST=$DATA/validation/mlm/$DSID
[[ ! -e "$WORK" && ! -e "$DEST" ]] || { echo "Existing work/output; preserve it and inspect before a retry." >&2; exit 1; }
mkdir -p "$WORK" "$DEST"
unset ATHENA_PROC_NUMBER ATHENA_CORE_NUMBER
cd "$WORK"
cp "$JOS/$DSID/"mc.*.py "$DEST/"
cp "$JOS/manifest.json" "$DEST/"
{
  date -Is
  echo "AtlasVersion=${AtlasVersion:-}"
  echo "MADPATH=${MADPATH:-}"
  echo "PY8PATH=${PY8PATH:-}"
  echo "LHAPDF_DATA_PATH=${LHAPDF_DATA_PATH:-}"
  echo "QUIRK_UFO_ROOT=$QUIRK_UFO_ROOT"
  command -v Gen_tf.py
  command -v condor_submit
  command -v condor_q
} > "$DEST/environment.txt"
set +e
Gen_tf.py --ecmEnergy=13000 --maxEvents=10000 --randomSeed="$SEED" \
  --jobConfig="$JOS/$DSID" --outputEVNTFile=EVNT.root \
  2>&1 | tee "$DEST/transform.log"
status=${PIPESTATUS[0]}
set -e
printf '%s\n' "$status" > "$DEST/exit_code.txt"
for f in log.generate EVNT.root; do [[ ! -f "$f" ]] || cp -p "$f" "$DEST/"; done
find . -maxdepth 1 -type f \( -name '*.tar.gz' -o -name '*.events' \) -exec cp -p {} "$DEST/" \;
find . -type f \( -name '*banner.txt' -o -name 'run_card.dat' -o -name 'param_card.dat' -o -name 'me5_configuration.txt' -o -name 'proc_card_mg5.dat' \) -print > "$DEST/diagnostic_paths.txt"
exit "$status"
