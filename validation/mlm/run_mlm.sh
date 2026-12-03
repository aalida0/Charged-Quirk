#!/usr/bin/env bash
# Run in a release-configured AF login shell. MadGraph submits its own Condor jobs.
set -euo pipefail
REP=${1:?Usage: run_mlm.sh doublet|triplet SEED [NEVENTS]}
SEED=${2:?Missing random seed}
NEVENTS=${3:-10000}
case "$REP" in
    doublet) DSID=999990; MODEL=Doublet ;;
    triplet) DSID=999991; MODEL=Triplet ;;
    *) echo "Choose doublet or triplet" >&2; exit 1 ;;
esac
[[ "$SEED" =~ ^[1-9][0-9]*$ && "$NEVENTS" =~ ^[1-9][0-9]*$ ]] || { echo "Invalid seed/events" >&2; exit 1; }
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
ROOT=$(cd "$HERE/../.." && pwd)
export QUIRK_UFO_ROOT=${QUIRK_UFO_ROOT:-$ROOT/models}
DATA=${QUIRK_AF_DATA:-/data/$USER/Charged-Quirk}
shopt -s nullglob
jos=("$HERE/$DSID"/mc.MGPy8EG_A14NNPDF23LO_Quirk"${MODEL}"_m*.py)
[[ ${#jos[@]} == 1 ]] || { echo "Expected exactly one mass-named JO in $HERE/$DSID" >&2; exit 1; }
JO="${jos[0]}"
command -v Gen_tf.py >/dev/null
command -v condor_submit >/dev/null
[[ -n "${QUIRK_CONTACT:-}" ]] || { echo "Set QUIRK_CONTACT to your own email" >&2; exit 1; }
release=${AtlasVersion:-}
if [[ -n "$release" && "$release" != 23.6.73 ]]; then
    echo "Expected AthGeneration 23.6.73; found AtlasVersion=$release" >&2; exit 1
fi
if [[ "$release" != 23.6.73 && "${AthGeneration_DIR:-}" != *23.6.73* && "$(command -v Gen_tf.py)" != *23.6.73* ]]; then
    echo "Cannot confirm AthGeneration 23.6.73. Run asetup AthGeneration,23.6.73 first." >&2; exit 1
fi
# Read literal JO settings without executing Athena imports.
TAG=$(python3 - "$JO" "$SEED" "$REP" <<'PY'
import ast,sys,re
from pathlib import Path
jo=Path(sys.argv[1])
match=re.fullmatch(r"mc\.MGPy8EG_A14NNPDF23LO_Quirk(Doublet|Triplet)_m([1-9][0-9]*)\.py",jo.name)
if not match or match[1].lower()!=sys.argv[3]:
    raise ValueError("Invalid JO filename or representation")
vals={"MASS":int(match[2])}
for node in ast.parse(Path(sys.argv[1]).read_text()).body:
    if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
        key=node.targets[0].id
        if key in {"REP","XQCUT","QCUT"}:
            vals[key]=ast.literal_eval(node.value)
assert vals["REP"] == sys.argv[3], "JO representation does not match launcher"
assert vals["MASS"]>0 and 0<vals["XQCUT"]<vals["QCUT"]
print("{REP}_M{MASS:g}_x{XQCUT:g}_q{QCUT:g}_seed".format(**vals)+sys.argv[2])
PY
)
WORK="$HERE/work/$TAG"
DEST="$DATA/validation/mlm/$TAG"
[[ ! -e "$WORK" && ! -e "$DEST" ]] || { echo "Run already exists: $TAG. Preserve it; use a new seed or resume export manually." >&2; exit 1; }
mkdir -p "$WORK/$DSID" "$DEST"
cp "$JO" "$WORK/$DSID/"
cp "$JO" "$DEST/"
{
    date -Is
    echo "AtlasVersion=${AtlasVersion:-}"
    echo "AthGeneration_DIR=${AthGeneration_DIR:-}"
    echo "MADPATH=${MADPATH:-}"
    echo "PY8PATH=${PY8PATH:-}"
    echo "LHAPDF_DATA_PATH=${LHAPDF_DATA_PATH:-}"
    echo "QUIRK_UFO_ROOT=$QUIRK_UFO_ROOT"
    echo "Seed=$SEED Events=$NEVENTS"
    command -v Gen_tf.py
    command -v condor_submit
    git -C "$ROOT" rev-parse HEAD || true
} > "$DEST/environment.txt"
unset ATHENA_PROC_NUMBER ATHENA_CORE_NUMBER
cd "$WORK"
set +e
Gen_tf.py --ecmEnergy=13000 --maxEvents="$NEVENTS" --randomSeed="$SEED" \
    --jobConfig="$WORK/$DSID" --outputEVNTFile=EVNT.root \
    2>&1 | tee "$DEST/transform.log"
status=${PIPESTATUS[0]}
set -e
echo "$status" > "$DEST/generation_exit_code.txt"
for f in log.generate EVNT.root; do
    [[ ! -f "$f" ]] || cp -p "$f" "$DEST/"
done
find . -maxdepth 1 -type f \( -name '*.tar.gz' -o -name '*.events' -o -name '*.lhe' -o -name '*.lhe.gz' \) -exec cp -p {} "$DEST/" \;
find . -type f \( -name '*banner.txt' -o -name 'run_card.dat' -o -name 'param_card.dat' -o -name 'me5_configuration.txt' -o -name 'proc_card_mg5.dat' \) -print > "$DEST/diagnostic_paths.txt"
(( status == 0 )) || exit "$status"
[[ -s EVNT.root ]] || { echo "Missing EVNT output" >&2; exit 1; }

# Export the accepted, fully showered EVNT records; never shower the LHE again.
set +e
python3 "$HERE/export_hepmc.py" EVNT.root events.hepmc \
    2>&1 | tee "$DEST/hepmc_export.log"
status=${PIPESTATUS[0]}
set -e
echo "$status" > "$DEST/hepmc_exit_code.txt"
(( status == 0 )) || exit "$status"
[[ -s events.hepmc ]] || { echo "Missing HepMC output" >&2; exit 1; }
python3 "$HERE/check_hepmc.py" events.hepmc "$NEVENTS" "$WORK/$DSID/$(basename "$JO")" \
    | tee "$DEST/hepmc_validation.log"
gzip -c events.hepmc > "$DEST/events.hepmc.gz.tmp"
mv "$DEST/events.hepmc.gz.tmp" "$DEST/events.hepmc.gz"
echo "Complete: $DEST/EVNT.root and $DEST/events.hepmc.gz"
