#!/bin/bash
# atlas_rec_sim.sh <M> "<Lambda list>" <dy|w> [card] : transport of the recoil-enriched triplet sample in the ATLAS-like card
# (as scan/ms/rec_sim.sh with the CMS-like card; output in out_atlas/, re-runnable through the .done markers)
M=$1; PROD=$3; CARD=${4:-/home/claude/charged-quirk/cards/atlas_like.card}
export MAMBA_ROOT_PREFIX=/home/claude/mm/root LD_LIBRARY_PATH=/home/claude/qd_build/quirkcore
RUN="/home/claude/mm/x/bin/micromamba run -p /home/claude/mm/env"
cd /home/claude/scan/ms
read DMEV CT < <(awk -v m="M=$M" '$1==m && $2=="triplet"{split($3,a,"=");split($5,b,"=");printf "%.6f %s\n", a[2]*1000, b[2]}' ms_params.txt)
TAB=$PWD/tab_triplet_M$M.txt; OD=out_atlas/triplet_${PROD}_M$M; mkdir -p $OD
NEV=$(grep -c "^E " M$M/rec_${PROD}.hepmc3)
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
/qsim/gen/hepmcFile $PWD/M$M/rec_${PROD}.hepmc3
/qsim/gen/quirksOnly true
/qsim/out/printEvery 100000
/run/initialize
/run/beamOn $NEV
EOM
  (cd $OD && $RUN /home/claude/qd_build/quirksim/quirksim -m $TAG.mac -t 1 -s 7 -o $TAG.root > $TAG.log 2>&1 && touch $TAG.done)
done
