import os
from MadGraphControl.MadGraphUtils import *

mass = int(os.path.basename(jofile).split('_m')[-1].split('.')[0])
model = os.path.expanduser('~/charged-quirks-sim/models/DiracTripletEW_FR_NLO_UFO')
particles = [(9000111, 'q1+', 'q1-', 3), (9000112, 'q0', 'q0~', 0), (9000113, 'q2-', 'q2+', -3)]

process = f"""
import model {model}
define p = g u c d s b u~ c~ d~ s~ b~
define j = p
define qx = q1+ q0 q2-
define qxbar = q1- q0~ q2+
generate p p > qx qxbar QED=2 @0
add process p p > qx qxbar j QED=2 @1
add process p p > qx qxbar j j QED=2 @2
output -f
"""

evgenConfig.nEventsPerJob = 10000
nevents = runArgs.maxEvents if runArgs.maxEvents > 0 else evgenConfig.nEventsPerJob
MADGRAPH_PDFSETTING = {"central_pdf": 331700, "pdf_variations": [],
                       "alternative_pdfs": [], "scale_variations": []}

process_dir = new_process(process)
modify_param_card(process_dir=process_dir, params={"MASS": {"9000111": str(mass)}})
modify_run_card(process_dir=process_dir, runArgs=runArgs, settings={
    "nevents": 3 * nevents, "iseed": runArgs.randomSeed, "ickkw": 1, "xqcut": 20, "ptj": 20,
    "drjj": 0.0, "drjl": 0.0, "ktdurham": -1.0,
    "maxjetflavor": 5, "asrwgtflavor": 5,
    "pdgs_for_merging_cut": "1, 2, 3, 4, 5, 21",
    "pdlabel": "lhapdf", "lhaid": 331700,
    "systematics_program": "none", "use_syst": False,
    "cut_decays": "F", "event_norm": "average",
    "dynamical_scale_choice": -1,
})
modify_config_card(process_dir=process_dir, settings={"run_mode": 1, "cluster_type": "condor"})
generate(process_dir=process_dir, runArgs=runArgs)
arrange_output(process_dir=process_dir, runArgs=runArgs, lhe_version=3, saveProcDir=True)

evgenConfig.description = f"Dirac quirk triplet, m={mass} GeV, LO 0-2j MLM"
evgenConfig.keywords = ["exotic", "BSM", "longLived", "drellYan"]
evgenConfig.contact = [os.environ["QUIRK_CONTACT"]]
evgenConfig.generators = ["MadGraph"]

for filename in ("g4_extrawhite.param", "pdgid_extras.txt", "susyParticlePdgid.txt"):
    with open(filename, "a") as f:
        for pid, _, _, _ in particles:
            f.write(f"{pid}\n")
            if filename != "susyParticlePdgid.txt":
                f.write(f"{-pid}\n")

include("Pythia8_i/Pythia8_A14_NNPDF23LO_EvtGen_Common.py")
include("Pythia8_i/Pythia8_MadGraph.py")

for pid, name, anti, charge in particles:
    genSeq.Pythia8.Commands += [
        f"{pid}:new = {name} {anti} 2 {charge} 0 {mass} 0.0 0.0 0.0 0.0",
        f"{pid}:isResonance = false", f"{pid}:mayDecay = false",
        f"{pid}:isVisible = {'true' if charge else 'false'}",
    ]

PYTHIA8_nJetMax = 2
PYTHIA8_qCut = 40.0
PYTHIA8_coneRadius = 1.0
PYTHIA8_nQmatch = 5
include("Pythia8_i/Pythia8_MLM_ClassicalMatch.py")
genSeq.Pythia8.Commands += ["JetMatching:doShowerKt = off"]
