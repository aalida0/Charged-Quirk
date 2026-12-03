# Local dummy DSID. Edit only the settings below for each production point.
# Public AthGeneration/MadGraphControl + Pythia8 fragments; no detector simulation.
REP = "doublet"          # "doublet" or "triplet"
MASS = 500              # GeV, common hard-process mass
XQCUT = 20              # GeV, ME kT cut
QCUT = 40               # GeV, shower matching cut
SAFETY = 3.0            # LHE / requested accepted events
N_JET_MAX = 2

import os
from pathlib import Path
from MadGraphControl.MadGraphUtils import (
    new_process, modify_run_card, modify_param_card, modify_config_card,
    generate, arrange_output,
)

models = {
    "doublet": (
        "DiracDoubletEW_FR_NLO_UFO",
        [(9900802, "qd+", "qd-", 3), (9900812, "qd0", "qd0~", 0)],
        ["qd+ qd-", "qd0 qd0~", "qd+ qd0~", "qd- qd0"],
    ),
    "triplet": (
        "DiracTripletEW_FR_NLO_UFO",
        [(9900822, "q1+", "q1-", 3), (9900832, "q0", "q0~", 0),
         (9900842, "q2-", "q2+", -3)],
        ["q1+ q1-", "q2+ q2-", "q1+ q0~", "q1- q0",
         "q2+ q0", "q2- q0~"],
    ),
}
if REP not in models or MASS <= 0 or not 0 < XQCUT < QCUT or SAFETY < 1:
    raise ValueError("Invalid quirk generation settings")
if int(runArgs.ecmEnergy) != 13000:
    raise ValueError("Pilot uses 13 TeV")
model, particles, channels = models[REP]
ufo = Path(os.environ["QUIRK_UFO_ROOT"]).resolve() / model
if not (ufo / "particles.py").is_file():
    raise RuntimeError("Missing validated UFO: " + str(ufo))

evgenConfig.nEventsPerJob = 10000
nevents = int(runArgs.maxEvents) if runArgs.maxEvents > 0 else evgenConfig.nEventsPerJob
evgenConfig.description = f"Dirac quirk {REP} M{MASS} GeV, 0-2j MLM, xqcut={XQCUT}, qCut={QCUT}"
evgenConfig.keywords = ["exotic", "BSM", "longLived", "drellYan"]
evgenConfig.contact = [os.environ["QUIRK_CONTACT"]]
evgenConfig.generators = ["MadGraph"]

MADGRAPH_PDFSETTING = {
    "central_pdf": 331700,
    "pdf_variations": [],
    "alternative_pdfs": [],
    "scale_variations": [],
}

lines = [f"import model {ufo}", "define p = g u c d s b u~ c~ d~ s~ b~", "define j = p"]
for nj in range(N_JET_MAX + 1):
    for channel in channels:
        verb = "generate" if len(lines) == 3 else "add process"
        lines.append(f"{verb} p p > {channel}" + " j" * nj + f" QCD={nj} QED=2 @{nj}")
process = "\n".join(lines + ["output -f"]) + "\n"
print("QUIRK_PROCESS:\n" + process)

process_dir = new_process(process)
modify_param_card(process_dir=process_dir, params={
    "MASS": {str(particles[0][0]): str(MASS), "23": "91.188"},
    "SMINPUTS": {"1": "132.50698", "2": "1.16639e-5"},
    "CKMBLOCK": {"1": "0.227736"},
})
modify_run_card(process_dir=process_dir, runArgs=runArgs, settings={
    "nevents": int(nevents * SAFETY),
    "iseed": int(runArgs.randomSeed),
    "pdlabel": "lhapdf",
    "lhaid": 331700,
    "ickkw": 1,
    "xqcut": XQCUT,
    "ptj": XQCUT,
    "drjj": 0.0,
    "drjl": 0.0,
    "ktdurham": -1.0,
    "maxjetflavor": 5,
    "asrwgtflavor": 5,
    "pdgs_for_merging_cut": "1, 2, 3, 4, 5, 21",
    "cut_decays": "F",
    "event_norm": "average",
    "dynamical_scale_choice": -1,
    "systematics_program": "none",
    "use_syst": False,
})
modify_config_card(process_dir=process_dir, settings={
    "run_mode": 1,
    "nb_core": 1,
    "cluster_type": "condor",
    "cluster_size": 100,
    "cluster_nb_retry": 2,
    "cluster_retry_wait": 300,
})
print("QUIRK_PILOT:", REP, MASS, XQCUT, QCUT, "requested LHE", int(nevents * SAFETY))
generate(process_dir=process_dir, runArgs=runArgs, grid_pack=False)
arrange_output(process_dir=process_dir, runArgs=runArgs, lhe_version=3, saveProcDir=True)

# Local TestHepMC allowlists, without a detector-specific specialConfig.
for filename in ("g4_extrawhite.param", "pdgid_extras.txt"):
    with open(filename, "a") as stream:
        for pid, _, _, _ in particles:
            stream.write(f"{pid}\n{-pid}\n")
with open("susyParticlePdgid.txt", "a") as stream:
    for pid, _, _, _ in particles:
        stream.write(f"{pid}\n")

include("Pythia8_i/Pythia8_A14_NNPDF23LO_EvtGen_Common.py")
include("Pythia8_i/Pythia8_MadGraph.py")

PYTHIA8_nJetMax = N_JET_MAX
PYTHIA8_qCut = QCUT
PYTHIA8_coneRadius = 1.0
PYTHIA8_nQmatch = 5
include("Pythia8_i/Pythia8_MLM_ClassicalMatch.py")
genSeq.Pythia8.Commands += [
    "JetMatching:doShowerKt = off",
    "PartonLevel:ISR = on",
    "PartonLevel:FSR = on",
    "PartonLevel:MPI = on",
    "HadronLevel:all = on",
]
for pid, name, antiname, charge3 in particles:
    genSeq.Pythia8.Commands += [
        f"{pid}:new = {name} {antiname} 2 {charge3} 0 {MASS} 0.0 0.0 0.0 0.0",
        f"{pid}:isResonance = false",
        f"{pid}:mayDecay = false",
        f"{pid}:isVisible = {'true' if charge3 else 'false'}",
    ]
print("QUIRK_PYTHIA_COMMANDS:", list(genSeq.Pythia8.Commands))
