#!/bin/bash
# ufo_rec_gen.sh <triplet|doublet> <dy|w|nn> <M> [pairptmin=180] : remapped MG5 LHE ($SMS/M<M>/<rep>/ufo_<ch>.lhe) -> quirkgen (Pythia shower/MPI, ufo_base.cmnd + 18:m0=M)
# -> pair pT > 180 GeV, |eta| < 2.5 filter -> jets/MET. Writes M<M>/<rep>/rec_<ch>.{hepmc3,npz,log,prep}, jm3_<ch>.npz (the log carries 'wrote N events, sigma = X pb' of
# the generated sample, used for the normalisation as in scan/ms/rec_gen.sh).
REP=$1; CH=$2; M=$3; PT=${4:-180}
B=/home/claude/qd_build; CQ=/home/claude/charged-quirk/scan; HERE=$CQ/ufo_check; SMS=${SMS:-/home/claude/scan/ms}
export MAMBA_ROOT_PREFIX=/home/claude/mm/root LD_LIBRARY_PATH=$B/quirkcore
RUN="/home/claude/mm/x/bin/micromamba run -p /home/claude/mm/env"
D=$SMS/M$M/$REP; cd $D || exit 1
N=$(grep -c "^<event>" ufo_$CH.lhe); [ $N -gt 10 ] || { echo "no events in $D/ufo_$CH.lhe" >&2; exit 1; }
{ cat $HERE/ufo_base.cmnd; echo "Beams:LHEF = $D/ufo_$CH.lhe"; echo "18:m0 = $M."; } > ufo_$CH.cmnd
rm -f fifo_$CH; mkfifo fifo_$CH
( PAIRPTMIN=$PT $RUN python3 $CQ/prep_gen_pair.py fifo_$CH rec_$CH.hepmc3 rec_$CH.npz 2.5 > rec_$CH.prep 2>&1 ) &
$RUN $B/quirksim/quirkgen $M $((N-5)) fifo_$CH ufo_$CH.cmnd 21 35 > rec_$CH.log 2>&1
wait; rm -f fifo_$CH
$RUN python3 $CQ/jetmet_gen.py rec_$CH.hepmc3 jm3_$CH.npz > jm3_$CH.log 2>&1
grep wrote rec_$CH.log; tail -1 rec_$CH.prep; tail -1 jm3_$CH.log
