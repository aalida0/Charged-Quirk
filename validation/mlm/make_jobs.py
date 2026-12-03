#!/usr/bin/env python3
"""Generate private AthGeneration MLM validation JOs (no official DSIDs)."""
from pathlib import Path
import argparse
import json

MODELS = {
    'doublet': ('DiracDoubletEW_FR_NLO_UFO', 9900802, ['qd+ qd-', 'qd0 qd0~', 'qd+ qd0~', 'qd- qd0']),
    'triplet': ('DiracTripletEW_FR_NLO_UFO', 9900822, ['q1+ q1-', 'q2+ q2-', 'q1+ q0~', 'q1- q0', 'q2+ q0', 'q2- q0~']),
}

PARTICLES = {
    'doublet': [(9900802, 'qd+', 'qd-', 3), (9900812, 'qd0', 'qd0~', 0)],
    'triplet': [(9900822, 'q1+', 'q1-', 3), (9900832, 'q0', 'q0~', 0), (9900842, 'q2-', 'q2+', -3)],
}

def make_jo(rep, mass, qcut, lhe_events):
    model, pdg, channels = MODELS[rep]
    lines = ['define p = g u c d s b u~ c~ d~ s~ b~', 'define j = p']
    for nj in range(3):
        for channel in channels:
            verb = 'generate' if len(lines) == 2 else 'add process'
            lines.append(f'{verb} p p > {channel}' + ' j'*nj + f' QCD={nj} QED=2 @{nj}')
    process = '\n'.join(lines) + '\noutput -f\n'
    return f'''# Private standalone phenomenology production validation; not an official ATLAS sample.
import os
from pathlib import Path
from MadGraphControl.MadGraphUtils import (new_process, modify_run_card, modify_param_card, modify_config_card, generate, arrange_output)

MODEL = {model!r}
MASS = {mass}
REP = {rep!r}
XCUT = 20
QCUT = {qcut}
LHE_EVENTS = {lhe_events}
QUIRK_PARTICLES = {PARTICLES[rep]!r}
UFO = Path(os.environ["QUIRK_UFO_ROOT"]).resolve() / MODEL
if not (UFO / "particles.py").is_file():
    raise RuntimeError("Missing validated UFO: " + str(UFO))
if int(runArgs.ecmEnergy) != 13000:
    raise RuntimeError("This pilot is configured for 13 TeV")

MADGRAPH_PDFSETTING = {{
    'central_pdf': 331700,
    'pdf_variations': [],
    'alternative_pdfs': [],
    'scale_variations': [],
}}

process = 'import model ' + str(UFO) + '\\n' + {process!r}
evgenConfig.nEventsPerJob = 10000
process_dir = new_process(process)
modify_param_card(process_dir=process_dir, params={{
    'MASS': {{'{pdg}': str(MASS), '23': '91.188'}},
    'SMINPUTS': {{'1': '132.50698', '2': '1.16639e-5'}},
    'CKMBLOCK': {{'1': '0.227736'}},
}})
modify_run_card(process_dir=process_dir, runArgs=runArgs, settings={{
    'nevents': LHE_EVENTS,
    'iseed': int(runArgs.randomSeed),
    'pdlabel': 'lhapdf',
    'lhaid': 331700,
    'ickkw': 1,
    'xqcut': XCUT,
    'ptj': XCUT,
    'drjj': 0.0,
    'drjl': 0.0,
    'ktdurham': -1.0,
    'maxjetflavor': 5,
    'asrwgtflavor': 5,
    'pdgs_for_merging_cut': '1, 2, 3, 4, 5, 21',
    'cut_decays': 'F',
    'event_norm': 'average',
    'dynamical_scale_choice': -1,
    'systematics_program': 'none',
    'use_syst': False,
}})
config_settings = {{
    'run_mode': 1,
    'nb_core': 1,
    'cluster_type': 'condor',
    'cluster_size': 100,
    'cluster_nb_retry': 2,
    'cluster_retry_wait': 300,
}}
modify_config_card(process_dir=process_dir, settings=config_settings)
print('QUIRK_PILOT:', REP, MASS, 'xqcut', XCUT, 'qCut', QCUT, 'LHE', LHE_EVENTS)
generate(process_dir=process_dir, runArgs=runArgs, grid_pack=False)
arrange_output(process_dir=process_dir, runArgs=runArgs, lhe_version=3, saveProcDir=True)

evgenConfig.description = f'Private Dirac quirk {{REP}} M{{MASS}} GeV, 0-2j MLM qCut {{QCUT}}'
evgenConfig.keywords = ['exotic', 'BSM', 'longLived', 'drellYan']
if os.environ.get('QUIRK_CONTACT'):
    evgenConfig.contact = [os.environ['QUIRK_CONTACT']]
evgenConfig.generators = ['MadGraph']
# These are local TestHepMC allowlists; do not attach the single-species
# Geant4 specialConfig to a multiplet or to the standalone transport.
for filename in ('g4_extrawhite.param', 'pdgid_extras.txt'):
    with open(filename, 'a') as stream:
        for pid, _, _, _ in QUIRK_PARTICLES:
            stream.write(str(pid) + '\\n' + str(-pid) + '\\n')
with open('susyParticlePdgid.txt', 'a') as stream:
    for pid, _, _, _ in QUIRK_PARTICLES:
        stream.write(str(pid) + '\\n')

include('Pythia8_i/Pythia8_A14_NNPDF23LO_EvtGen_Common.py')
include('Pythia8_i/Pythia8_MadGraph.py')
PYTHIA8_nJetMax = 2
PYTHIA8_qCut = QCUT
PYTHIA8_coneRadius = 1.0
PYTHIA8_nQmatch = 5
include('Pythia8_i/Pythia8_MLM_ClassicalMatch.py')
genSeq.Pythia8.Commands += [
    'JetMatching:doShowerKt = off',
    'PartonLevel:ISR = on',
    'PartonLevel:FSR = on',
    'PartonLevel:MPI = on',
    'HadronLevel:all = on',
]
# Explicitly register the stable Dirac species in the Athena Pythia interface.
# Positive PDG does not imply positive electric charge.
for pid, name, antiname, charge3 in QUIRK_PARTICLES:
    genSeq.Pythia8.Commands += [
        f'{{pid}}:new = {{name}} {{antiname}} 2 {{charge3}} 0 {{MASS}} 0.0 0.0 0.0 0.0',
        f'{{pid}}:isResonance = false',
        f'{{pid}}:mayDecay = false',
        f'{{pid}}:isVisible = {{"true" if charge3 else "false"}}',
    ]
print('QUIRK_PILOT_PYTHIA_COMMANDS:', list(genSeq.Pythia8.Commands))
'''

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, default=Path('JOs'))
    p.add_argument('--lhe-events', type=int, default=30000)
    p.add_argument('--nominal-qcut', type=int, default=40)
    a=p.parse_args()
    if a.lhe_events < 10000 or a.nominal_qcut <= 20: p.error('LHE events >=10000 and qCut>20 required')
    if a.output.exists(): p.error('Output directory already exists; choose a fresh path')
    cases=[(r,500,a.nominal_qcut) for r in MODELS]
    cases += [(r,500,q) for q in (30,50) if q != a.nominal_qcut for r in MODELS]
    cases += [(r,m,a.nominal_qcut) for m in (100,2000) for r in MODELS]
    a.output.mkdir(parents=True)
    manifest=[]
    for i,(r,m,q) in enumerate(cases):
        dsid=999990+i
        d=a.output/str(dsid); d.mkdir()
        name=f'mc.MGPy8EG_A14NNPDF23LO_Quirk_{r}_M{m}_q{q}.py'
        src=make_jo(r,m,q,a.lhe_events)
        compile(src,name,'exec')
        (d/name).write_text(src)
        manifest.append(dict(dsid=dsid,rep=r,mass=m,qcut=q,xqcut=20,lhe_events=a.lhe_events,evnt_target=10000,seed=610000+i,jo=str(d/name)))
    (a.output/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    for x in manifest: print(x['dsid'],x['rep'],x['mass'],x['qcut'],x['seed'])
if __name__=='__main__': main()
