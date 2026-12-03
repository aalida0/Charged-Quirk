# Charged-quirk AF MLM pilot

Private standalone phenomenology generation; not official ATLAS samples. Target AthGeneration 23.6.73 and MG5 3.8.1. Verify actual versions from the transform log. The JOs expect the actual validated renumbered FeynRules/NLOCT UFOs, not the legacy reference models.

## Model prerequisites

Place the validated directories under `models/DiracDoubletEW_FR_NLO_UFO` and `models/DiracTripletEW_FR_NLO_UFO` in this checkout, or set `QUIRK_UFO_ROOT` to their parent directory. The nominal model directories have been added to this branch; their positive PDG IDs were inspected. Use these validated local-build exports, not the legacy references. Do not substitute legacy meson-colliding IDs. Exclude `__pycache__`, `*.pyc`, and `py3_model.pkl` from a model release and check upstream redistribution terms.

| Representation | Positive PDG codes (particle fields) |
|---|---|
| Doublet | 9900802 (+1), 9900812 (0) |
| Triplet | 9900822 (+1), 9900832 (0), 9900842 (-1) |

## AF execution

From the repository root in an AF login shell:

```bash
setupATLAS
asetup AthGeneration,23.6.73
export QUIRK_AF_ROOT="$PWD"
export QUIRK_CONTACT="your-email@example.org"  # replace with your actual email
export QUIRK_JOS="$PWD/validation/mlm/JOs_atlas"
python3 validation/mlm/make_jobs.py --output "$QUIRK_JOS" --lhe-events 30000
bash validation/mlm/run_job.sh 999990
```

In a second release-configured shell, set `QUIRK_AF_ROOT`, `QUIRK_JOS` and `QUIRK_CONTACT` consistently and run `bash validation/mlm/run_job.sh 999991`. Do not submit the launcher as an outer Condor job. Enable the existing AF internal Condor wrapper/configuration if needed. `QUIRK_AF_DATA` defaults to `/data/$USER/Charged-Quirk`. Work remains in `validation/mlm/work`; EVNT and logs are copied to the data area. Set `QUIRK_CONTACT` to your own valid email; the launcher requires it for JO metadata.

| JO ID | Representation | Mass (GeV) | qCut (GeV) |
|---|---|---:|---:|
| 999990 | Doublet | 500 | 40 |
| 999991 | Triplet | 500 | 40 |
| 999992 | Doublet | 500 | 30 |
| 999993 | Triplet | 500 | 30 |
| 999994 | Doublet | 500 | 50 |
| 999995 | Triplet | 500 | 50 |
| 999996 | Doublet | 100 | 40 |
| 999997 | Triplet | 100 | 40 |
| 999998 | Doublet | 2000 | 40 |
| 999999 | Triplet | 2000 | 40 |

IDs above assume the default nominal qCut. Run only the first two initially. Ten thousand accepted EVNT events per configuration; 30k LHE events is provisional oversampling, not a measured matching efficiency. No recoil filter or final lifetime is applied. LO 0–2 parton matrix elements, NNPDF4.0 NLO hard-process PDF, A14 shower tune, xqcut=20 GeV, five matching flavours. Matching settings remain provisional. NLO normalization is not applied in this pilot.

## Validation gates

Inspect transform exit codes, actual MG and Pythia versions, effective run/param/config cards, internal Condor activity, matching settings, efficiency, EVNT quirk content and LHE archives. Do not infer the matching efficiency from 10000/30000 because the transform stops at the requested accepted event count. The classical MLM hook is intentionally the only merging hook. Do not add a competing DJR hook without checking the release; if needed use a separate full-stream Pythia diagnostic with the exact same LHE input and settings. Check DJR smoothness, matching-scale stability, ISR and recoil spectra, species and quirk-number conservation, and the downstream transport interface before the full mass scan.

This template has not been executed in AthGeneration 23.6.73 or on AF. If MadGraphUtils or Pythia fragments differ, inspect the installed release and adapt. Keep public standalone cards for eventual reproducibility.

## ATLAS-style JO safeguards

Local dummy DSIDs 999990–999999 use the standard `mc.MGPy8EG_...py` naming convention, public A14/EvtGen, MadGraph and classical MLM fragments. Stable multiplet particles are explicitly registered with the correct charge and spin, and the local TestHepMC allowlists cover both signs of each PDG. No custom ATLAS filter or single-species Geant4 specialConfig is used: this is an unfiltered generation-level pilot. The filename describes the shower tune; the hard-process PDF remains 331700. Confirm the effective run card and configuration. If the installed release drops DECAY entries during param-card rewriting, diagnose this in the generated card rather than assuming a patch from another release applies.

The version guard accepts AthGeneration_DIR or the transform path as release evidence when AtlasVersion is unset; it does not silently bypass a missing release setup. Generate a fresh JOs directory if an old one exists.

The nominal 20/40 GeV xqcut/qCut pair remains a provisional test; do not treat it as validated by another model's matching prescription. The public classical MLM fragment configures the matching hook and its parameters. In the effective run card we require ptj=xqcut, ktdurham=-1, ickkw=1 and 5F matching.
