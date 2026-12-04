#!/usr/bin/env python3
"""Closure checks of one model-native sample set (ufo_lhe_gen.sh -> ufo_rec_gen.sh -> atlas_rec_sim.sh SAMPLES=ufo), per channel dy / w:
 1 sigma of the generated sample (quirkgen log) = multiplicity x sigma_LO of ufo_sigma_K.csv (triplet 2: both Dirac charge states, doublet 1), +-3%;
 2 final-state ids in the transport output: dy -> (-17, 17), w -> (-17, 18) or (17, -18), nothing else;
 3 decayed charged quirks per event: dy 2, w 1 (>= 98% of events: the rest escape or time out);
 4 cmnd mass 18:m0 = M and the transported ctau/dm = the ms_params.txt row;
 5 recoil-filter fraction (prep_gen 'kept X of Y'), printed with the Pythia-template value of the same M when present (information, no threshold).
usage: ufo_closure.py <ms dir> <triplet|doublet> <M> <ufo_sigma_K.csv> [Lambda_eV=100] [out_root=out_ufo]; exit code 1 if a check fails"""
import sys, re, glob, collections, numpy as np, uproot, csv
base, rep, M, kf = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
L = sys.argv[5] if len(sys.argv) > 5 else '100'; OUT = sys.argv[6] if len(sys.argv) > 6 else 'out_ufo'
MULT = {'triplet': 2., 'doublet': 1.}[rep]; bad = 0
def check(ok, msg):
    global bad; bad += not ok; print(('PASS ' if ok else 'FAIL ') + msg)
pr = {(r['rep'], r['ch'], int(r['M_GeV'])): r for r in csv.DictReader(open(kf))}
par = next(l for l in open(f'{base}/ms_params.txt') if l.startswith(f'M={M} {rep} '))
dm, ct = (float(x) for x in re.match(r'M=\d+ \w+ dm=([\d.eE+-]+) GeV ctau=([\d.]+) mm', par).groups())
for ch in ('dy', 'w'):
    sd = f'{base}/M{M}/{rep}'
    t = open(f'{sd}/rec_{ch}.log').read(); sg = float(re.search(r'sigma = ([\d.eE+-]+) pb', t).group(1)) * 1e3
    if (rep, ch, M) in pr: lo = MULT * float(pr[(rep, ch, M)]['sigma_LO_fb']); check(abs(sg / lo - 1) < .03, f'{rep} {ch} M={M}: sigma generated {sg:.4g} fb vs {MULT:g} x sigma_LO table = {lo:.4g} fb ({sg / lo - 1:+.1%})')
    else: print(f'SKIP {rep} {ch} M={M}: no sigma_LO row in {kf} (generated {sg:.4g} fb)')
    if glob.glob(f'{sd}/ufo_{ch}.cmnd'): cm = open(f'{sd}/ufo_{ch}.cmnd').read(); check(abs(float(re.search(r'18:m0 = ([\d.]+)', cm).group(1)) - M) < 1e-6, f'{ch}: 18:m0 = M in ufo_{ch}.cmnd')
    else: print(f'SKIP {ch}: no ufo_{ch}.cmnd (HepMC route: the quirk mass is checked by ufo_hepmc_to_quirk.py)')
    kept = re.search(r'kept (\d+) of (\d+)', open(f'{sd}/rec_{ch}.prep').read()); tp = f'{base}/M{M}/rec_{ch}.prep'
    tk = re.search(r'kept (\d+) of (\d+)', open(tp).read()) if glob.glob(tp) else None
    print(f'INFO {ch}: recoil filter keeps {int(kept[1]) / int(kept[2]):.2%}' + (f' (Pythia template {int(tk[1]) / int(tk[2]):.2%})' if tk else ''))
    fn = glob.glob(f'{base}/{OUT}/{rep}_{ch}_M{M}/L{L}_c*.root')
    if not fn: print(f'SKIP {ch}: no transport output L{L}'); continue
    mac = open(fn[0].replace('.root', '.mac')).read()
    check(abs(float(re.search(r'decayCtau ([\d.]+) mm', mac)[1]) - ct) < 1e-3 and abs(float(re.search(r'decayDelta ([\d.]+) MeV', mac)[1]) - dm * 1e3) < 1e-3, f'{ch}: transport ctau={ct} mm, dm={dm * 1e3:.3f} MeV as in ms_params.txt')
    a = uproot.open(fn[0])['events'].arrays(['q_pdg', 'dec_side'], library='np')
    ids = collections.Counter(tuple(sorted(int(v) for v in p)) for p in a['q_pdg']); okset = {(-17, 17)} if ch == 'dy' else {(-17, 18), (-18, 17)}
    check(sum(n for k, n in ids.items() if k in okset) / len(a['q_pdg']) > .99, f'{ch}: final-state ids {dict(ids)}')
    nd = np.array([len({int(s) for s in d}) for d in a['dec_side']]); want = 2 if ch == 'dy' else 1
    check((nd == want).mean() > .98, f'{ch}: decayed charged quirks per event = {want} in {(nd == want).mean():.1%} of events')
sys.exit(1 if bad else 0)
