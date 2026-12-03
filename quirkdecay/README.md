# quirkdecay: charged-quirk decay step for QuirkPheno

A patch against [tvami/QuirkPheno](https://github.com/tvami/QuirkPheno) at commit `d91cb27` (Apache-2.0; derived from the ATLAS Athena Quirks extension; keep upstream LICENSE/NOTICE) that lets a charged quirk Q+- decay to a neutral quirk Q0 plus soft visible products while the infracolor string stays attached. Cite the QuirkPheno code and paper for everything the patch does not change.

## What it does

* `QuirkDecay` (new `G4VDiscreteProcess`): mean free path beta*gamma*c*tau, which is memoryless, so re-sampling when a suspended track resumes is exact. At decay the parent is killed, a neutral quirk (PDG |pdg|+1, or the same PDG in identity mode) and the products are created, and the string state is handed over to the neutral track (`BeginHandover()` in `QuirkInfracolorForce`), so no partner is freed.
* Kinematics: own exact 2/3-body generator (Geant4's `G4PhaseSpaceDecayChannel` fails numerically for M0 ~ 500 GeV, Delta ~ 0.36 GeV). Weights: constant for one pion; spin-averaged heavy-fermion tensor x lepton tensor for l nu (vector-like W* coupling); (k1-k2)^m (k1-k2)^n for pi pi0. No static-source shortcut: the heavy recoil is exact.
* Decay table (`make_decay_table.py <dm_GeV> <kappa> <M_GeV> <out.txt> [--charge -1]`): partial widths from `../ctau/ctau.py`; lines "weight daughter(s)", at most two visible daughters, charge conservation checked; antiquirk channels use conjugates.
* Macro commands: `/quirk/decayCtau`, `/quirk/decayDelta`, `/quirk/decayTable`, `/quirk/decayIdentity`. New ntuple columns: decay vertex/time, product kinematics and product hits (neutral quirk makes no hits).

## Build and run

```
QP_WORK=/path/to/work ./apply_and_build.sh     # clone, pin, git apply, build
cd $QP_WORK/QuirkPheno
build/quirksim/quirksim -m macros/ident.mac -t 2 -o ident.root   # identity test
build/quirksim/quirksim -m macros/lep.mac   -t 2 -s 21 -o lep.root
python3 /path/to/quirkdecay/validate_decay.py lep.root 500 0.356 6.21196
```

`apply_and_build.sh` was not run end-to-end from a fresh clone; the patch itself was checked with `git apply --check` on a pristine checkout of `d91cb27`, and the build was done from the equivalent working tree with Geant4 11.4.3.

## Validation done (M = 500 GeV, Delta = 356 MeV, c*tau = 6.212 mm, leptonic table, 2 x 500 events)

* Proper decay time vs exponential: KS p = 0.04 and 0.40 (mean 6.27 +- 0.21 and 6.39 +- 0.20 mm).
* Four-momentum conserved per decay to float precision.
* Rest-frame mean energy: e 173.2/181.0 (+-3.1) vs 177.9 MeV; mu 207.8/208.5 (+-2.4) vs 206.8 MeV (static-source spectrum E p (Delta-E)^2).
* Identity mode (neutral daughter same PDG): string handover reproduces the undecayed run (see `macros/ident.mac`).
* Vacuum A/B test of the handover (`validation/`, field-free card, 300 DY pairs, Lambda = 300 eV, c*tau = 300 mm, Delta = 2 MeV; A = charged pair decaying, B = same kinematics with a neutral quirk from the start): distributions agree (KS p = 0.99-1.00 for end energy, time, z, maximum separation; paired mean differences <= 1.5 sigma, <= 3e-3 of the mean) but not event by event (median relative difference 1e-3 - 1e-2, tails to tens of per cent in x, y). The same spread appears between identity-decay runs with different decay points (c*tau = 100, 300, 1000 mm) and between an identity run and a run with no decay (c*tau = 1e12): it is the step discretisation of the string integration (the decay point changes the step sequence), not the handover. Run `validation/cmp.py` (event by event) and `validation/ks.py` (distributions).
* An earlier flat-invariant-matrix-element generator gave a 3.7% high muon mean (214 vs 207 MeV); the exact flat-Dalitz MC agreed with it (216 +- 1), showing the static reference needs the E_l E_nu matrix-element factor. The tensor weighting fixes this.
* pi pi0 weight: non-negative and below its rejection bound on random configurations; the pi pi0 channel has not been validated against its analytic spectrum in the simulation.

## Transport change (not decay physics)

With the decay process present, a free quirk (Lambda = 10, 30 eV, c*tau = 1 m) reproducibly segfaulted at event 530 of the Drell-Yan sample. Cause: hIoni repeatedly defined a step of 8e-17 mm, which QuirkTransportation takes as a "forced" step (`moveTinySteps`) and moves the quirk by the full string vector, here 50 m, to a point outside the world; a delta electron was then created there. The same events run without the decay process, and with c*tau = 1e9 mm, did not crash. Fix in `QuirkTransportation`: a forced step that ends outside the world kills the quirk. The actual source of the tiny hIoni step was not identified; the killed quirk would have left the world anyway, but its hits along the forced path are lost. I tried treating sub-tolerance steps as zero instead; that gave an infinite loop, so it is not used.

## Limits

* The Pythia card of the repository generates Drell-Yan Q+Q- (the neutral PDG is accepted in gun/HepMC mode); `../scan/massscan/` adds W*-mediated Q+Q0 samples (Pythia process 3021 with a vector-like W') and a LO coupling re-weighting of the Drell-Yan events.
* Hadronic continuum above ~0.8 GeV is not modelled; at most two visible products; rho dynamics absent from the pi pi0 weight.
* Stopped quirks are killed before they decay unless `keepStopped` is set.
* The neutral quirk has string interactions only.
* The handover is validated by the identity test and the vacuum A/B test above (agreement in distribution, per-event noise at the integration-step level), not against external code.
* Delta m(M) is the one-loop Dirac-doublet/triplet value; no two-loop correction (a few MeV).

## Triplet demo (M = 500 GeV, Delta = 167 MeV, kappa = 2, c*tau = 53.9 mm; `macros/triplet.mac`, 3000 events, gun mode)

* 97.5% pi, 2.3% e, 0.3% mu (table); simulated e fraction 140/6000.
* Proper time KS p = 0.86; pion rest-frame |p*| = 91.686 MeV vs 91.687 analytic (N = 5849, no spread); electron mean 83.1 +- 2.7 vs 83.5 MeV.
* Kink angle between Q+ and Q0 is at most p*/p ~ 0.3 mrad: unobservable, so the signature is the termination of the heavy track plus a ~100 MeV pion, not a visible kink. Figure and script: `../demo/`.
* Gun mode uses two fixed quirk momenta, so the decay-point distribution is illustrative, not a production kinematics result.

## Proper-time hazard test (P0-A)

The survival law of a charged endpoint is exp[-(1/tau0) int dt/gamma(t)], and the string accelerates the endpoint, so the decay clock must run in the accumulated proper time, not in lab time over the initial boost. `quirkdecay/patches/0002-proper-time-columns.patch` (applies on top of 0001) adds three ntuple columns per quirk, filled only while the quirk is charged: `q_tauT` (sum of dt/gamma, trapezoid of the step end points), `q_tauH` (exact for a constant force inside each step, p(t) = p0 + F t), `q_tauG` (sum of ds/(beta gamma c) with beta gamma at the pre-step point, which is how the decay process accumulates its interaction lengths); all in mm (c*tau). `validation/hazard_test.py <ctau_mm> <M_GeV> files...` gives the exposure estimator c*tau_hat = (sum of exposure)/(number of decays) with error c*tau_hat/sqrt(D) (valid with right-censoring) and the Kaplan-Meier survival against exp(-u); `validation/hazard_plot.py` makes `validation/hazard_survival.png`; numbers in `validation/hazard_results.txt`. Triplet table, M = 500 GeV, 3000 charged quirks per vacuum run (1500 gun events, field-free `vacuum.card`), 2702 in the production-kinematics runs.

| Scenario | c*tau0 (mm) | exact (H) / c*tau0 | Geant4 bookkeeping (G) | naive t_lab/gamma_0 |
|---|---:|---:|---:|---:|
| constant velocity (Lambda = 1 eV, pair flying together) | 300 | 1.003 +- 0.018 | 1.003 | 1.003 |
| pair oscillation (1 keV, pair flying together) | 100 | 0.987 +- 0.018 | 0.987 | 0.983 |
| pair oscillation (3 keV), older binary, trapezoid T | 300 | 0.986 +- 0.018 | 0.986 | 0.982 |
| back-to-back 800 GeV quirks, 300 eV (stress: gamma 1.9 -> 1 at the turning points) | 300 | 1.055 +- 0.018 (3.0 sigma; seed 13: 1.059) | 0.997 | 0.869 (-7 sigma) |
| M = 500 recoil sample (rec_ufo), 300 eV, CMS-like card | 56.23 | 1.029 +- 0.019 | 1.018 | 1.001 |
| same, 1 keV | 56.23 | 1.019 +- 0.019 | 1.000 | 0.902 (-5 sigma) |

Result: the decay clock of the simulation (G column) follows the exponential law in its own bookkeeping by construction, and the exact proper time accumulated before the decay agrees with the input lifetime within errors for flying pairs and oscillating pairs, and to +2.9 +- 1.9% (300 eV) and +1.9 +- 1.9% (1 keV) on the production recoil sample, i.e. 1.0-1.5 sigma, not significant. In the stress case, where beta gamma changes by a large factor inside a step, the quirks accumulate 5.5 +- 1.8% (3 sigma, reproduced with two seeds) more proper time than the process sampled. Cause: the decay process proposes the step to the decay point with beta gamma at the start of the step. The naive law with the initial boost is 10% (-5 sigma) off at 1 keV on the production sample, so the string-aware accumulation is needed and present. Kaplan-Meier curves lie within 0.03 of exp(-u) (figure).

Limits of this test: (i) no event is right-censored (c*tau is short compared with the detector and the time window), so the censoring handling of the estimator is exercised only trivially; (ii) `q_tauH` assumes a constant force and no energy loss inside a step, so in material it is only an approximation (it agrees with the trapezoid to 0.1%); (iii) step-size variation was not run because no step control is exposed (a fix would be an override of `PostStepGetPhysicalInteractionLength` that integrates the exact proper time of the previous step and caps the step by beta E / T, not done); (iv) the stable limit with the new columns was not re-run (the identity and no-decay runs above predate them); (v) one seed per configuration. For the paper: the decay clock reproduces the proper-time law to within 3% (statistical 2%) on the production kinematics and at most 6% in a stress case; a lifetime shift of this size changes the decay-in-volume fractions by less than the 14-30% Monte Carlo errors of the pilot.
