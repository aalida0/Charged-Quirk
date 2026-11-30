# Theory freeze audit — 2026-11-30

Status: GO_FOR_THEORY_DEVELOPMENT / NOT_READY_FOR_THEORY_FREEZE

Public-only independent phenomenology. Audit baseline Charged-Quirk 22fc176b3d9c5030d5318419d43682c60c86c52f; QuirkSim feature/dirac-triplet-ew-lo 9c38d006244c06ee2eaac2e288c209e9d21c7bcf. Proper-time instrumentation is on separate validation/proper-time branch; neither branch is a validated release.

## Model contract
Dirac vectorlike SU(3)c singlets, fundamental SU(N_IC), N_IC >= 2, no light hidden matter, doublet (T,Y)=(1/2,1/2), triplet (1,0). Common gauge-invariant tree mass; pole splitting applied in transport. Explicitly choose a charged reference pole mass (existing Charged-Quirk convention) and reconcile QuirkSim neutral-reference convention. Define Lambda via the physical string tension sigma=Lambda^2, not automatically a running coupling's Lambda_MSbar. Spectator hard-production approximation excludes hidden radiation and hidden virtual corrections. No claimed complete hidden-sector NLO prediction.

## Freeze gates
| Gate | State | Acceptance |
|---|---|---|
| Representation and tree currents | analytical pass | both UFOs reproduce A/Z/W vector currents including neutral doublet Z |
| One-loop spectrum | numerical formula pass | same EW inputs, independent loop integral, explicit mass convention |
| Higher-order lifetime | open | consistent central prescription and justified uncertainties; test triplet threshold sensitivity |
| Decay widths and spectra | partial | exact phase space, physical pion masses, matching dipion form factor, validated differential spectra; fail closed on invalid sampling |
| LO/NLO QCD UFO | triplet partial, doublet open | full channel inventory, gauge checks, UV/IR cancellation, scale/PDF uncertainty, reproducible builder pinned to source |
| Production-to-transport interface | partial | on-shell mass mapping, charge and hidden-pair identity, neutral pair support, no double counting N_IC, preserve event weights |
| Proper-time transport | instrumentation only | independent clock closure, exponential lifetime, convergence, censoring treatment |
| String dynamics/handover | partial | total endpoint plus string energy/momentum, vacuum and field tests, convergence, both decays |
| Termination | open | no silent loss due to forced steps/stopping; quantify all termination reasons |
| Hidden physics | open | justify string-only approximation, radiation/annihilation assumptions and applicability domain |
| Release | blocked | all required gates passed or explicitly scoped with quantified uncertainty; pinned environment and regression fixtures |

## Independently evaluated one-loop benchmark
MW=80.377 GeV, MZ=91.1876 GeV, alpha=1/127.95, sin2thetaW=1-MW^2/MZ^2. Loop f(r)=2 integral_0^1 (1+x) log[x^2+(1-x)r^2] dx. Doublet dm=alpha*M/(4*pi)*(f(MZ/M)-f(0)); triplet dm=alpha2*M/(4*pi)*(f(MW/M)-cw2*f(MZ/M)-sw2*f(0)). Independent numerical comparison with the algebraic structure of ctau.py gives agreement <1 eV for masses 100–10000 GeV. This is formula closure, not an external precision prediction.
| M GeV | doublet dm MeV | triplet dm MeV | doublet ctau mm | triplet ctau mm |
|---|---|---|---|---|
|300|313.5469|164.0226|9.5305|59.4500|
|500|328.8572|165.6972|8.1097|56.2017|
|1000|341.7967|166.5797|7.1189|54.6118|
|2000|348.8400|166.8435|6.6458|54.1516|
Lifetimes are static-source pi/e/mu only. At M=500 GeV lowering splitting by 3 MeV increases lifetimes by 3.15% and 10.79% respectively. This is sensitivity, not a prescribed uncertainty.

## Specific code findings
- Doublet has Z-mediated neutral pair production; existing LHE adapter asserts exactly one charged partner for every neutral endpoint. Extend and validate neutral-neutral events.
- Triplet six DY channels are complete at the specified Born order. Existing NLO check covers half Dirac rate vs wino; reported ratios 0.970,0.970,0.952 at 300,500,1000 GeV; same-input fixed-scale matrix element closure reported to 0.1%. No new MG5 execution in this audit.
- Preserve physical particle vs antiparticle/hidden string endpoint distinction even when charge-based transport IDs collapse degenerate triplet species. Document why equivalent for force-only transport; retain original PDG metadata.
- Decay table uses GS dipion form factor in rate but C++ omits it in differential generation; equal charged/neutral pion mass threshold in rates. Fix together; validate spectrum and normalization against independent integration.
- make_decay_table.py lacks explicit validity guards; C++ generate() warns on bound violation and can silently return after rejection exhaustion. Fail closed; test forbidden channels and both charge signs.
- Decay scheduling uses spatial mean free path beta*gamma*ctau. Changing velocity within a step and suspension require numerical validation, not just memorylessness.
- QuirkTransportation forced tiny step outside world kills track; this can lose hits. Resolve or quantify before freeze. Stopped quirks also require an explicit policy.
- Existing proper-time estimate from average endpoint gamma is not exact. Use dedicated instrumentation branch and an independently integrated clock.

## Public references
- Cirelli, Fornengo, Strumia, hep-ph/0512090.
- Ibe et al., arXiv:1212.5989; arXiv:2210.16035; arXiv:2312.08087. Check representation/scheme applicability before importing precision corrections.
- Kang and Luty, arXiv:0805.4642.
- QuirkPheno, https://github.com/tvami/QuirkPheno (pin d91cb27).
- QuirkSim triplet source and production scope: theory/dirac_triplet_ew/TripletDirac.fr; studies/TRIPLET_NLO_QCD_UFO.md.
- Charged-Quirk: ctau/ctau.py, quirkdecay/patches/0001-quirk-decay.patch, scan/ufo_check/README.md.

No Geant4/MG5 execution or exhaustive literature audit was completed here. No physics changes made on this branch. Start with a common spectrum/decay contract and regression fixtures, then doublet UFO and transport validation; do not generate production grids yet.
