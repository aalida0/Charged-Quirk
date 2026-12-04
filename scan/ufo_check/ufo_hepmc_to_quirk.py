#!/usr/bin/env python3
"""Showered HepMC3 (Asciiv3) events of the new FeynRules models -> the stream the recoil filter reads: final-state quirk ids remapped to the transport ids
(see ufo_lhe_to_quirk.py), events renumbered 1..N across all input files (the event number is the key that links the jets/MET file and the transport output).
Also writes the log the analysis reads ('quirkgen: wrote N events, sigma = X pb': N = events read, i.e. BEFORE the recoil filter; sigma = mean of the last
GenCrossSection (pb) of each file, weighted by its events) and checks the quirk mass in the particle lines against M.
Input must be HepMC3 Asciiv3 (the transport reads only that); gz allowed. HepMC2 (IO_GenEvent) is refused: convert it first.
usage: ufo_hepmc_to_quirk.py <M GeV> <out.hepmc3 | -> <out.log> in.hepmc3[.gz] [...]     self-test: ufo_hepmc_to_quirk.py --test"""
import sys, gzip, re, collections, io
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from ufo_lhe_to_quirk import pair_ids, CH, NEU
QUIRK = set(CH) | NEU

def process(ev, M, mass_bad):
    """ev: list of lines of one event; remaps the final-state quirk P lines in place"""
    fin = []
    for k, l in enumerate(ev):
        if l.startswith('P '):
            t = l.split()
            if int(t[3]) in QUIRK and t[-1] == '1':
                fin.append((k, int(t[3])))
                if abs(float(t[8]) - M) > 0.5: mass_bad.append(float(t[8]))
    for k, nid in pair_ids(fin).items():
        t = ev[k].split(); t[3] = str(nid); ev[k] = ' '.join(t) + '\n'

def convert(M, fout, flog, fins):
    o = sys.stdout if fout == '-' else open(fout, 'w'); n = 0; xs = []; mass_bad = []; ids = collections.Counter(); first = True
    for fin in fins:
        opn = gzip.open if fin.endswith('.gz') else open; nf = 0; sig = None; ev = None; head = True
        with opn(fin, 'rt') as f:
            for l in f:
                if head and l.startswith('HepMC::IO_GenEvent'): raise SystemExit(f'{fin}: HepMC2 input; convert to HepMC3 Asciiv3 first')
                if l.startswith('E ') or l.startswith('HepMC::Asciiv3-END'):
                    if ev is not None:
                        process(ev, M, mass_bad); ids[tuple(sorted(int(x.split()[3]) for x in ev if x.startswith('P ') and abs(int(x.split()[3])) in (17, 18) and x.split()[-1] == '1'))] += 1
                        o.writelines(ev); ev = None
                    if l.startswith('HepMC::Asciiv3-END'): break
                    head = False; n += 1; nf += 1; t = l.split(); t[1] = str(n); ev = [' '.join(t) + '\n']
                elif ev is None:
                    if first: o.write(l)                       # header of the first file only
                else:
                    ev.append(l)
                    if l.startswith('A 0 GenCrossSection'): sig = float(l.split()[3])
        assert nf > 0 and sig is not None, f'{fin}: no events or no GenCrossSection attribute (events read: {nf})'
        xs.append((nf, sig)); first = False
    o.write('HepMC::Asciiv3-END_EVENT_LISTING\n')
    if o is not sys.stdout: o.close()
    sg = sum(a * b for a, b in xs) / n
    assert not mass_bad, f'quirk mass in the file differs from M={M}: {sorted(set(mass_bad))[:3]}'
    spread = max(b for _, b in xs) / min(b for _, b in xs) - 1
    open(flog, 'w').write(f'quirkgen: wrote {n} events, sigma = {sg:.6e} pb\nids {dict(ids)}\nsigma per input file spread {spread:.1%}\n')
    print(f'{n} events, sigma = {sg:.4e} pb, ids {dict(ids)}' + (f'  WARNING: sigma differs by {spread:.0%} between files' if spread > .05 else ''), file=sys.stderr)

def selftest():
    def evt(*pp): return ['E 1 1 9\n', 'U GEV MM\n', 'A 0 GenCrossSection 1.5e-02 0.0 -1 -1\n'] + [f'P {i + 1} 0 {p} 1.0 2.0 3.0 500.0 {M} 1\n' for i, (p, M) in enumerate(pp)] + ['P 9 0 2212 0 0 6500 6500 0.938 4\n']
    for pp, want in [(((9000211, 500.), (-9000211, 500.)), [-17, 17]), (((9000211, 500.), (-9000212, 500.)), [-17, 18]), (((9000212, 500.), (-9000212, 500.)), [-18, 18])]:
        e = evt(*pp); process(e, 500., []); assert sorted(int(l.split()[3]) for l in e if l.startswith('P ') and abs(int(l.split()[3])) in (17, 18)) == want, (pp, e)
    bad = []; process(evt((9000211, 501.), (-9000211, 501.)), 500., bad); assert bad
    import tempfile, os
    d = tempfile.mkdtemp(); fs = []
    for k in range(2):
        fs.append(f'{d}/in{k}.hepmc3'); open(fs[-1], 'w').write('HepMC::Version 3.03.00\nHepMC::Asciiv3-START_EVENT_LISTING\n' + ''.join(''.join(evt((9000211, 500.), (-9000212, 500.))) for _ in range(3)).replace('E 1 1 9', 'E 7 1 9') + 'HepMC::Asciiv3-END_EVENT_LISTING\n')
    convert(500., f'{d}/o.hepmc3', f'{d}/o.log', fs)
    t = open(f'{d}/o.hepmc3').read(); assert [l.split()[1] for l in t.splitlines() if l.startswith('E ')] == list('123456') and t.count('START_EVENT') == 1 and t.count('END_EVENT') == 1
    assert 'wrote 6 events, sigma = 1.500000e-02 pb' in open(f'{d}/o.log').read()
    print('self-test OK')
if __name__ == '__main__':
    if sys.argv[1] == '--test': selftest()
    else: convert(float(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4:])
