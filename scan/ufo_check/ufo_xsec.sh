#!/bin/bash
# ufo_xsec.sh <triplet|doublet> <dy|w|nn> <M> : sigma_LO (nn23lo1) and fixed-order sigma_NLO-QCD (nn23nlo) of one production channel of the new FeynRules models, both with the
# model default EW inputs and the same process set, K = NLO/LO; appends a row to scan/data/massscan/ufo_sigma_K.csv (rep,ch,M_GeV,sigma_LO_fb,sigma_NLO_fb,err_NLO_fb,K).
# Process set (one charge-conjugate-related half of the Dirac multiplet): triplet dy = q1+q1-, w = q1+q0~ + q1-q0; doublet dy = qd+qd-, w = qd+qd0~ + qd-qd0, nn = qd0qd0~ (doublet only).
# sigma_NLO has no NLL resummation (about 3-5% below the public NLO+NLL wino tables). Build the first process directories one at a time (parallel builds collide).
REP=$1; CH=$2; M=$3
UFO_T=${UFO_T:-/home/claude/ufo_rev/t}; UFO_D=${UFO_D:-/home/claude/ufo_rev/d}; WORK=${WORK:-/home/claude/ufo_rev}
OUT=$(cd $(dirname $0) && pwd)/../data/massscan/ufo_sigma_K.csv
export MAMBA_ROOT_PREFIX=/home/claude/mm/root; RUN="/home/claude/mm/x/bin/micromamba run -p /home/claude/mm/env python -I"; MG5=/home/claude/ext/mg5amcnlo/bin/mg5_aMC
case $REP/$CH in
  triplet/dy) MOD=$UFO_T; MP=MQT; A="p p > q1+ q1-"; B="";;
  triplet/w)  MOD=$UFO_T; MP=MQT; A="p p > q1+ q0~"; B="p p > q1- q0";;
  doublet/dy) MOD=$UFO_D; MP=MQD; A="p p > qd+ qd-"; B="";;
  doublet/w)  MOD=$UFO_D; MP=MQD; A="p p > qd+ qd0~"; B="p p > qd- qd0";;
  doublet/nn) MOD=$UFO_D; MP=MQD; A="p p > qd0 qd0~"; B="";;
  *) echo "usage: $0 triplet|doublet dy|w|nn M (nn: doublet only)" >&2; exit 2;;
esac
build() { # <dir> <suffix: '' or ' [QCD]'>
  [ -d $1 ] && return; { echo "import model $MOD"; echo "generate $A$2"; [ -n "$B" ] && echo "add process $B$2"; echo "output $1 -f"; } > $1.gen.mg5
  $RUN $MG5 $1.gen.mg5 > $1.gen.log 2>&1 || { echo "build of $1 failed, see $1.gen.log" >&2; exit 1; }; }
build $WORK/xlo_${REP}_$CH ""; build $WORK/xnlo_${REP}_$CH " [QCD]"
printf 'launch %s -n M%s\nset nevents 500\nset iseed 5\nset systematics_program none\nset ebeam1 6500\nset ebeam2 6500\nset %s %s\n' $WORK/xlo_${REP}_$CH $M $MP $M > $WORK/xlo_${REP}_$CH.M$M.mg5
printf 'launch %s -n M%s\nfixed_order=ON\nset ebeam1 6500\nset ebeam2 6500\nset %s %s\nset req_acc_FO 0.003\n' $WORK/xnlo_${REP}_$CH $M $MP $M > $WORK/xnlo_${REP}_$CH.M$M.mg5
$RUN $MG5 $WORK/xlo_${REP}_$CH.M$M.mg5 > $WORK/xlo_${REP}_$CH.M$M.log 2>&1
$RUN $MG5 $WORK/xnlo_${REP}_$CH.M$M.mg5 > $WORK/xnlo_${REP}_$CH.M$M.log 2>&1
LO=$(grep "Cross-section" $WORK/xlo_${REP}_$CH.M$M.log | tail -1 | awk '{print $3*1000}')
read NLO ERR < <(grep "Total cross section" $WORK/xnlo_${REP}_$CH.M$M.log | tail -1 | awk '{print $4*1000, $6*1000}')
[ -n "$LO" ] && [ -n "$NLO" ] || { echo "no cross section found, see $WORK/x*_${REP}_$CH.M$M.log" >&2; exit 1; }
[ -f $OUT ] || echo "rep,ch,M_GeV,sigma_LO_fb,sigma_NLO_fb,err_NLO_fb,K" > $OUT
awk -v r=$REP -v c=$CH -v m=$M -v lo=$LO -v n=$NLO -v e=$ERR 'BEGIN{printf "%s,%s,%s,%.5g,%.5g,%.3g,%.4f\n", r,c,m,lo,n,e,n/lo}' | tee -a $OUT
