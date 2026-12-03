# ATLAS-like tracker card (central, simplified)

`make_atlas_like.py` writes `atlas_like.card` in the QuirkPheno card grammar (cm, tesla; see the upstream `cards/README.md` for the keywords; the CMS-like
card of the upstream repository is untouched and remains the stable-limit regression). This is a **standalone public-information model, not an ATLAS
simulation**. It exists so that the number of distinct pixel and SCT layers crossed by a decaying charged quirk follows the ATLAS layer structure (IBL plus
three pixel layers, all inside r = 125 mm; four SCT layers) instead of the CMS one (four pixel layers up to r = 160 mm, then strips from r = 255 mm).

```
python3 cards/make_atlas_like.py --out cards/atlas_like.card          # central tracker + effective outer shells
python3 cards/make_atlas_like.py --outer none                         # tracker only
python3 cards/make_atlas_like.py --tk-scale 0.8 / 1.2 --support alt   # material variations
python3 cards/make_atlas_like.py --endcaps                            # provisional endcap disks (not validated)
python3 cards/xray_scan.py cards/atlas_like.card 0 0.5 1              # straight-ray X/X0 per volume group
cards/atlas_rec_sim.sh <M> "<Lambda list>" <dy|w>                     # transport of the recoil-enriched triplet samples
```

Status legend: **P** published quantity, **D** derived from published inputs, **A** effective approximation / provisional seed that still has to be checked
against the primary reference (this file records what the card uses, not that the number has been verified in this repository).

| Volume | Card value | Status |
|---|---|---|
| beam pipe | Be, r = 23.5 mm, 0.8 mm, central section \|z\| < 3 m, stainless steel beyond (as the CMS-like card) | P (radius, thickness, A2); length A |
| IBL | r = 33.25 mm (mid-plane), 200 um Si, half-length 330 mm | P (A2-A4) |
| pixel B-layer, L1, L2 | r = 50.5, 88.5, 122.5 mm, 250 um Si, half-length 400.5 mm | P/A (A1, A3) |
| SCT barrel | r = 299, 371, 443, 514 mm, one effective 570 um shell per layer (two sides = one crossing), half-length 749 mm | P/A (A1, A3, A5) |
| passive material | `X0_passive = X0_total - t_Si/X0_Si` with inclusive seeds IBL 0.015, other pixel layers 0.0345, pixel-SCT services 0.011, SCT layers 0.0215, TRT region 0.264 X0, in the QuirkPheno C/Al/Cu/Kapton proxy (a model choice, not the ATLAS composition) | A (seeds from Run-1 cumulative budgets, A1; not a Run-2 per-layer map) |
| field | 2 T, r < 1150 mm, \|z\| < 2700 mm | P (strength), A (volume) |
| outer shells (`--outer effective`) | solenoid 0.66 X0 at r = 1230 mm; EM barrel 22 X0 of a homogenised Pb/LAr mixture from r = 1500 mm; Tile barrel 7.4 lambda_I of a homogenised steel/scintillator mixture from r = 2280 mm; central only | A, not validated; for the energy loss and string dynamics of quirks that leave the tracker |
| boundaries | PIX (150, 410), SCT (560, 760), TRK (1150, 2700), ECALIN, HCALIN, CALOOUT (mm) | exit times are written out; an exit through \|z\| beyond the modelled barrel is an exit into an unmodelled region |

Nominal radii are used as sensor mid-planes (shell = r -/+ t/2). Silicon X0 = 9.37 cm, Be 35.28 cm (PDG). Hits are Geant4 sensitive-volume visits, one per continuous
visit of a layer; they are not reconstructed tracks.

## Checks done

* Geant4 overlap check: 25 of 25 placements OK (default card).
* `xray_scan.py` at eta = 0: tracker X/X0 = 0.482, equal to the sum of the seeds; silicon alone 0.0345 (pixel 0.0101, SCT 0.0243); eta = 0.5: 0.543, eta = 1: 0.743.
  This reproduces the card targets by construction. **It is not a comparison with the public ATLAS material profile**, which has not been digitised here; the
  forward region (eta > 1) has no service peak and is not usable.
* A 300-event M = 500 GeV transport run (triplet, Lambda = 300 eV, physical lifetime) gives hits in PXB layers 1-4 and SCT layers 1-4 (det ids 2 and 4; 6 and 7 are the
  calorimeter 'sens' volumes and do not count as tracker hits), 384 of 384 charged endpoints decayed.

## Not done / limits

* No comparison with the public ATLAS material-versus-eta profile (needs digitisation with errors); passive-material and support-composition variations (`--tk-scale`,
  `--support alt`) exist but their effect on the results has not been quantified yet.
* The radii and half-lengths were taken from the earlier card specification; the SCT endcap z positions and ring radii (provisional) are not used unless `--endcaps`.
* Only the central geometry is validated (|eta| < 1); initial pseudorapidity does not guarantee that a quirk stays in the barrel: check the exit flags.
* No TRT straws, no pile-up, no channel electronics, no calorimeter response; MET response is bracketed elsewhere.
* Intrinsic resolutions used in the recast smearing (10 um pixel, 17 um SCT r-phi) are the public values of the alignment paper (A3), not validated for quirk hits.
