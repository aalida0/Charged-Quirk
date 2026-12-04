#!/bin/bash
# ufo_lhe_gen.sh <triplet|doublet> <dy|w|nn> <M> <nev> [seed] : MG5 LO events of one production channel of the new FeynRules models (model default EW inputs,
# default Cabibbo angle, nn23lo1, 13 TeV), PDG ids remapped to 17/18 -> $SMS/M<M>/<rep>/ufo_<ch>.lhe. dy = Q+Q- (+Q2-Q2+ for the triplet), w = Q Q0bar (all W* channels), nn = Q0 Q0bar (doublet only, Z-mediated; no charged track, used by the monojet recast).
# env: UFO_T / UFO_D = model directories, SMS = sample root (default /home/claude/scan/ms), WORK = MG5 process dirs (default /home/claude/ufo_rev).
REP=$1; CH=$2; M=$3; NEV=$4; SEED=${5:-31}
UFO_T=${UFO_T:-/home/claude/ufo_rev/t}; UFO_D=${UFO_D:-/home/claude/ufo_rev/d}; SMS=${SMS:-/home/claude/scan/ms}; WORK=${WORK:-/home/claude/ufo_rev}
HERE=$(cd $(dirname $0) && pwd)
export MAMBA_ROOT_PREFIX=/home/claude/mm/root; RUN="/home/claude/mm/x/bin/micromamba run -p /home/claude/mm/env python -I"; MG5=/home/claude/ext/mg5amcnlo/bin/mg5_aMC
case $REP/$CH in
  triplet/dy) MOD=$UFO_T; MP=MQT; PROC="generate p p > q1+ q1-
add process p p > q2- q2+";;
  triplet/w)  MOD=$UFO_T; MP=MQT; PROC="generate p p > q1+ q0~
add process p p > q1- q0
add process p p > q2- q0~
add process p p > q2+ q0";;
  doublet/dy) MOD=$UFO_D; MP=MQD; PROC="generate p p > qd+ qd-";;
  doublet/w)  MOD=$UFO_D; MP=MQD; PROC="generate p p > qd+ qd0~
add process p p > qd- qd0";;
  doublet/nn) MOD=$UFO_D; MP=MQD; PROC="generate p p > qd0 qd0~";;
  *) echo "usage: $0 triplet|doublet dy|w|nn M nev [seed] (nn: doublet only)" >&2; exit 2;;
esac
P=$WORK/lhe_${REP}_${CH}
[ -d $P ] || { printf 'import model %s\n%s\noutput %s -f\n' $MOD "$PROC" $P > $P.gen.mg5; $RUN $MG5 $P.gen.mg5 > $P.gen.log 2>&1 || { echo "process generation failed, see $P.gen.log" >&2; exit 1; }; }
printf 'launch %s -n M%s_s%s\nset nevents %s\nset iseed %s\nset systematics_program none\nset ebeam1 6500\nset ebeam2 6500\nset %s %s\n' $P $M $SEED $NEV $SEED $MP $M > $P.M$M.mg5
$RUN $MG5 $P.M$M.mg5 > $P.M$M.log 2>&1
LHE=$P/Events/M${M}_s${SEED}/unweighted_events.lhe.gz; [ -f $LHE ] || { echo "no events, see $P.M$M.log" >&2; exit 1; }
mkdir -p $SMS/M$M/$REP; python3 $HERE/ufo_lhe_to_quirk.py $LHE $SMS/M$M/$REP/ufo_$CH.lhe
grep "Cross-section" $P.M$M.log | tail -1
