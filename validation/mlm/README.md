# Charged-quirk AF MLM pilot

## Recommended workflow: two mass-named JOs

Use `999990/mc.MGPy8EG_A14NNPDF23LO_QuirkDoublet_m500.py` for the doublet and `999991/mc.MGPy8EG_A14NNPDF23LO_QuirkTriplet_m500.py` for the triplet. Rename the selected JO to select a positive integer mass in GeV. Athena's legacy generation skeleton exposes the selected `jofile` to the JO; the launcher and HepMC validator independently parse the same filename. Keep exactly one `mc.*.py` in each dummy DSID directory. Edit `XQCUT`, `QCUT` or `SAFETY` only for dedicated variations. Each JO has its fixed representation, particle table and production channels. The old make_jobs.py/run_job.sh workflow is retained only for reference.

Private standalone phenomenology generation; not centrally registered ATLAS samples. Target AthGeneration 23.6.73 and MG5 3.8.1. The validated renumbered doublet and triplet UFOs are under `models/` at the repository root. Set `QUIRK_UFO_ROOT` only to override their parent directory.

```bash
cd ~/Charged-Quirk
git switch validation/af-mlm-pilot
git pull --ff-only origin validation/af-mlm-pilot
setupATLAS
asetup AthGeneration,23.6.73
export QUIRK_CONTACT='your actual email address'
# Both JO filenames initially specify m500.
bash validation/mlm/run_mlm.sh doublet 610001 10000
# In another release-configured shell:
bash validation/mlm/run_mlm.sh triplet 610002 10000
```

For other masses, rename the corresponding JO, e.g. `mv validation/mlm/999990/mc.MGPy8EG_A14NNPDF23LO_QuirkDoublet_m500.py validation/mlm/999990/mc.MGPy8EG_A14NNPDF23LO_QuirkDoublet_m1000.py`. Work and output directories encode representation, mass, xqcut, qCut and seed. The launcher snapshots the JO before execution, so subsequent edits do not change the recorded configuration. No outer Condor submission is needed. The MadGraphControl JO requests internal Condor; confirm effective config and actual Condor activity in the pilot.

## Outputs

`/data/$USER/Charged-Quirk/validation/mlm/<tag>/` (override the base with `QUIRK_AF_DATA`):

- `EVNT.root`: accepted Athena events after Pythia, MLM and EvtGen.
- `events.hepmc.gz`: the same accepted events exported as HepMC3 ASCII with GeV/mm units, using the public Athena TruthIO `WriteHepMC` algorithm. No second shower or matching step.
- `transform.log`, `log.generate` (when present), LHE archives (when present), JO snapshot, environment and exit-code records, HepMC export/validation logs.
- `diagnostic_paths.txt` identifies cards and banners retained in the shared home work directory.

The launcher validates the event count, finite event weights, units, final quirk masses and allowed pairs before publishing the compressed HepMC file. For a failed export, the EVNT file is retained; rerun the exporter without generating new events, from a release-configured shell:

```bash
python3 validation/mlm/export_hepmc.py /path/to/EVNT.root /path/to/events.hepmc
python3 validation/mlm/check_hepmc.py /path/to/events.hepmc 10000 /path/to/saved/mc.JO.py
gzip /path/to/events.hepmc
```

Choose a fresh output filename if a failed export already left one. The exporter uses public Athena MainServicesCfg, PoolReadCfg and WriteHepMC; the exact installed release interface has not yet been executed. Keep the EVNT if this step needs adaptation. Do not convert an unshowered LHE file and call it accepted MLM output. Preserve normalization metadata and compare HepMC weights to EVNT in the pilot.

## Nominal settings and validation

13 TeV, LO 0–2 partons, NNPDF4.0 NLO hard-process PDF (331700), A14+EvtGen shower, 5F matching, xqcut=20 GeV, qCut=40 GeV, kT-MLM. These scales are provisional. 10k accepted events, 3x LHE oversampling. No recoil filter or final lifetime; no NLO normalization applied. Positive IDs: doublet 9900802 (+1), 9900812 (0); triplet 9900822 (+1), 9900832 (0), 9900842 (-1). Both signs of each PDG are included in TestHepMC allowlists. No single-species Geant4 specialConfig or custom detector packages.

Inspect actual MG and Pythia versions, effective cards, Condor activity, matching settings, efficiency, EVNT/HepMC identity and weights. Do not infer matching efficiency from 10000/30000, since the transform stops after the accepted-event target. Check DJR smoothness, matching-scale stability, ISR/recoil spectra, transport conversion and channel normalization before full production. The classical MLM hook is the only matching hook; use separate diagnostics if DJRs are unavailable.

The earlier combined doublet JO reached MG5 3.8.1 survey compilation on AF. The split JOs preserve its physics settings, but have not yet been executed through the entire chain. HepMC export remains to be validated. If the release rewrites the parameter card incorrectly, diagnose the actual DECAY and mass blocks rather than assuming a patch from another release applies. Public standalone cards remain necessary for paper reproducibility.

## Slow survey initialization

MG5 3.8.1 `madgraph/madevent/gen_ximprove.py:get_helicity` prints `Compiling for process N/M` before compiling `gensym`, executing it, compiling `madevent_forhel`, running a local helicity test and rewriting optimized matrix-element sources. Inspect process trees, CPU times, working directories and compiler/matrix-file timestamps before diagnosing a hang. Internal Condor integration can still be idle during this phase. Do not start a second survey in the same process tree. If profiling confirms that helicity recycling is the bottleneck, a fresh diagnostic run with `hel_recycling=False` can skip that optimization; compare rates before adopting it in production. No default physics or optimization settings were changed for the filename migration.
