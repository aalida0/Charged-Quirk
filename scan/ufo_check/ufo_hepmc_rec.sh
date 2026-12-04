#!/bin/bash
# ufo_hepmc_rec.sh <triplet|doublet> <dy|w|nn> <M> <pairptmin|-> in.hepmc3[.gz] [...] : showered HepMC3 events of one channel (new FeynRules models, quirks as final-state
# particles with the model PDG ids) -> ids remapped to 17/18, pair pT > 180 GeV (default) and |eta| < 2.5 filter, jets/MET. Same outputs as ufo_rec_gen.sh (the LHE route):
# M<M>/<rep>/rec_<ch>.{hepmc3,npz,log,prep}, jm3_<ch>.npz. rec_<ch>.log carries N (events read, before the filter) and sigma (GenCrossSection, pb).
REP=$1; CH=$2; M=$3; PT=$4; shift 4; [ "$PT" = - ] && PT=180
CQ=/home/claude/charged-quirk/scan; SMS=${SMS:-/home/claude/scan/ms}
export MAMBA_ROOT_PREFIX=/home/claude/mm/root RUN="/home/claude/mm/x/bin/micromamba run -p /home/claude/mm/env"
D=$SMS/M$M/$REP; mkdir -p $D; cd $D || exit 1
rm -f fifo_$CH; mkfifo fifo_$CH
( PAIRPTMIN=$PT $RUN python3 $CQ/prep_gen_pair.py fifo_$CH rec_$CH.hepmc3 rec_$CH.npz 2.5 > rec_$CH.prep 2>&1 ) &
python3 $CQ/ufo_check/ufo_hepmc_to_quirk.py $M fifo_$CH rec_$CH.log "$@" || { kill %1 2>/dev/null; rm -f fifo_$CH; exit 1; }
wait; rm -f fifo_$CH
$RUN python3 $CQ/jetmet_gen.py rec_$CH.hepmc3 jm3_$CH.npz > jm3_$CH.log 2>&1
head -1 rec_$CH.log; tail -1 rec_$CH.prep; tail -1 jm3_$CH.log
