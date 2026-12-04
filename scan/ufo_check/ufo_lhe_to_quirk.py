#!/usr/bin/env python3
"""Remap the PDG ids of the new FeynRules quirk models (Dirac triplet 9000111/2/3, Dirac doublet 9000211/2) in an LHE file to the ids of the
transport (|pdg| 17 charged, 18 neutral partner).
Charge convention of the transport/Pythia: +17 has charge -1 (tau' like), so charge -1 -> +17, charge +1 -> -17; the neutral partner of a W*-mediated
pair gets the opposite sign of its charged partner (as the W' -> -17 18 of the Pythia chain). Neutral-neutral pairs (doublet Q0 Q0bar via Z) keep their
own sign (Q0 -> 18, Q0bar -> -18); they carry no charged track and are only needed for the cross-section bookkeeping.
Species (Q1 vs Q2) is dropped (degenerate, same transport).
Triplet: 9000111 q1+ (charge +1), 9000112 q0, 9000113 q2- (charge -1). Doublet: 9000211 qd+ (charge +1), 9000212 qd0. Anti-particles carry the opposite sign.
usage: ufo_lhe_to_quirk.py in.lhe[.gz] out.lhe      self-test: ufo_lhe_to_quirk.py --test"""
import sys, gzip, re
CH = {9000111: +1, -9000111: -1, 9000113: -1, -9000113: +1, 9000211: +1, -9000211: -1}   # charge of the (anti)particle
NEU = {9000112, -9000112, 9000212, -9000212}

def pair_ids(finals):
    """finals: [(key, pdg)] of the final-state quirks of one event -> {key: transport id}"""
    chg = [(k, p) for k, p in finals if p in CH]
    neu = [(k, p) for k, p in finals if p in NEU]
    assert len(chg) + len(neu) == 2 == len(finals), f'expected a quirk pair, got {len(chg)} charged + {len(neu)} neutral (+ {len(finals) - len(chg) - len(neu)} other)'
    newid = {k: (-17 if CH[p] > 0 else 17) for k, p in chg}                              # charge -1 -> +17
    for k, p in neu:
        if chg: assert len(chg) == 1; newid[k] = 18 if newid[chg[0][0]] < 0 else -18      # opposite sign to the charged partner
        else: newid[k] = 18 if p > 0 else -18                                              # Q0 Q0bar
    return newid

def remap(body):
    """body: the particle lines of one LHE event; returns {line index: new pdg id} for the final-state quirks"""
    rows = []
    for k, l in enumerate(body):
        t = l.split()
        if len(t) >= 13 and not l.startswith('<') and not l.startswith('#'): rows.append((k, int(t[0]), int(t[1])))
    return pair_ids([(k, p) for k, p, st in rows if st == 1 and (p in CH or p in NEU)])

def convert(fin, fout):
    opn = gzip.open if fin.endswith('.gz') else open
    nev = 0
    with opn(fin, 'rt') as f, open(fout, 'w') as o:
        ev = None
        for line in f:
            if line.startswith('<event>'): ev = [line]; continue
            if ev is None: o.write(line); continue
            ev.append(line)
            if line.startswith('</event>'):
                body = ev[2:-1]
                for k, nid in remap(body).items(): body[k] = re.sub(r'^\s*-?\d+', f'{nid:>10d}', body[k], count=1)
                o.write(ev[0] + ev[1]); o.writelines(body); o.write(ev[-1]); ev = None; nev += 1
    print(f'remapped {nev} events')

def _row(pid, st): return f' {pid:>9d} {st:>2d} 1 2 0 0 1.0 2.0 3.0 500.0 500.0 0. 0. 9.\n'
def selftest():
    def ev(*rows): return [_row(2, -1), _row(-2, -1)] + [_row(p, 1) for p in rows]
    ids = lambda rows: sorted(remap(ev(*rows)).values())
    assert ids([9000111, -9000111]) == [-17, 17]                  # triplet DY q1+ q1-
    assert ids([9000113, -9000113]) == [-17, 17]                  # triplet DY q2- q2+
    assert ids([9000211, -9000211]) == [-17, 17]                  # doublet DY
    assert remap(ev(9000211, -9000212)) == {2: -17, 3: 18}        # doublet W*: qd+ qd0~ -> -17 18
    assert remap(ev(-9000211, 9000212)) == {2: 17, 3: -18}        # doublet W*: qd- qd0 -> +17 -18
    assert remap(ev(9000111, -9000112)) == {2: -17, 3: 18}        # triplet W*
    assert remap(ev(9000212, -9000212)) == {2: 18, 3: -18}        # doublet NN
    try: remap(ev(9000211, 9000111, 9000112)); raise SystemExit('3-quirk event accepted')
    except AssertionError: pass
    print('self-test OK')
if __name__ == '__main__':
    selftest() if sys.argv[1] == '--test' else convert(*sys.argv[1:3])
