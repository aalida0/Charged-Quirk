#!/bin/bash
# atlas_rec_sim.sh <M> "<Lambda list>" <dy|w> [card] : transport of the recoil-enriched sample in the ATLAS-like card.
# env REP=triplet|doublet (default triplet); SAMPLES=template (Pythia W'/DY templates, M<M>/rec_<p>.hepmc3, out_atlas) | ufo (new FeynRules models,
# M<M>/<REP>/rec_<p>.hepmc3 from scan/ufo_check/ufo_rec_gen.sh, out_ufo). Output in $OUTROOT/<REP>_<p>_M<M>/, re-runnable through the .done markers.
M=$1; PROD=$3; CARD=${4:-/home/claude/charged-quirk/cards/atlas_like.card}
REP=${REP:-triplet}; SAMPLES=${SAMPLES:-template}
if [ $SAMPLES = ufo ]; then SUB=M$M/$REP; OUTROOT=${OUTROOT:-out_ufo}; else SUB=M$M; OUTROOT=${OUTROOT:-out_atlas}; fi
export MAMBA_ROOT_PREFIX=/home/claude/mm/root LD_LIBRARY_PATH=/home/claude/qd_build/quirkcore
RUN="/home/claude/mm/x/bin/micromamba run -p /home/claude/mm/env"
cd ${SMS:-/home/claude/scan/ms}
read DMEV CT < <(awk -v m="M=$M" -v r=$REP '$1==m && $2==r{split($3,a,"=");split($5,b,"=");printf "%.6f %s\n", a[2]*1000, b[2]}' ms_params.txt)
[ -n "$CT" ] || { echo "no ms_params.txt row for M=$M $REP" >&2; exit 1; }
HEPMC=$PWD/$SUB/rec_${PROD}.hepmc3; [ -f $HEPMC ] || { echo "missing $HEPMC" >&2; exit 1; }
TAB=$PWD/tab_${REP}_M$M.txt; [ -f $TAB ] || { echo "missing $TAB" >&2; exit 1; }
OD=$OUTROOT/${REP}_${PROD}_M$M; mkdir -p $OD
NEV=$(grep -c "^E " $HEPMC)
for L in $2; do
  TAG=L${L}_c${CT}; [ -f $OD/$TAG.done ] && continue
  cat > $OD/$TAG.mac <<EOM
/quirk/mass $M GeV
/quirk/lambda $L eV
/quirk/decayCtau $CT mm
/quirk/decayDelta $DMEV MeV
/quirk/decayTable $TAB
/qsim/card $CARD
/qsim/gen/mode hepmc
/qsim/gen/hepmcFile $HEPMC
/qsim/gen/quirksOnly true
/qsim/out/printEvery 100000
/run/initialize
/run/beamOn $NEV
EOM
  (cd $OD && $RUN /home/claude/qd_build/quirksim/quirksim -m $TAG.mac -t 1 -s 7 -o $TAG.root > $TAG.log 2>&1 && touch $TAG.done)
done
