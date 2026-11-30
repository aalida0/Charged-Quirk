#!/usr/bin/env python3
"""Validate the recorded charged-parent clock; never silently drop censored endpoints.

ROOT schema comes from 0001-quirk-decay.patch. Times are ns. A PASS applies
to one benchmark only, not the whole transport. No endpoint-averaged gamma.
"""
import argparse
import json
import sys
import numpy as np
from scipy import stats

C_MM_NS = 299.792458
FIELDS = ("evt", "q_pdg", "q_reason", "dec_side", "dec_proper_ns",
          "q_charged_proper_ns", "q_charged_quad_ns", "q_charged_left_ns",
          "q_charged_steps", "q_charged_bad_steps")


def exponential_check(x, margin=0.05, alpha=0.01):
    """x = c*proper_time/ctau, one fixed endpoint per independent event."""
    x = np.asarray(x, dtype=float)
    n = len(x)
    if n < 2:
        return {"n": n, "status": "INCONCLUSIVE"}
    if not np.all(np.isfinite(x)) or np.any(x < 0):
        return {"n": n, "status": "FAIL"}
    ks = stats.kstest(x, "expon")
    # Exact exponential-mean confidence interval under the assumed model.
    lo = 2*x.sum()/stats.chi2.ppf(0.975, 2*n)
    hi = 2*x.sum()/stats.chi2.ppf(0.025, 2*n)
    if ks.pvalue < alpha or hi < 1-margin or lo > 1+margin:
        status = "FAIL"
    elif lo >= 1-margin and hi <= 1+margin:
        status = "PASS"
    else:
        status = "INCONCLUSIVE"
    return dict(n=n, mean=float(x.mean()), mean_ci95=[float(lo), float(hi)],
                ks_D=float(ks.statistic), ks_p=float(ks.pvalue), status=status)


def audit(rows, expected_events, channel, ctau_mm, margin=0.05):
    if expected_events <= 0 or ctau_mm <= 0 or not 0 < margin < 1:
        raise ValueError("invalid expected events, ctau or equivalence margin")
    tau_ns = ctau_mm/C_MM_NS
    expected_n = 2 if channel == "dy" else 1
    pools = {"first_charged": [], "second_charged": []}
    clock, quad, left = [], [], []
    missing, malformed, bad_steps, endpoints, censored = 0, 0, 0, 0, 0
    reasons = {}
    seen = set()
    for row in rows:
        event = int(row["evt"])
        if event in seen:
            malformed += 1
        seen.add(event)
        qkeys = [k for k in FIELDS if k.startswith("q_")]
        if any(len(row[k]) != 2 for k in qkeys):
            malformed += 1
            continue
        pdg = row["q_pdg"]
        sides = [i for i, p in enumerate(pdg) if abs(p) == 17]
        if len(sides) != expected_n or any(abs(p) not in (17, 18) for p in pdg):
            malformed += 1
            continue
        endpoints += len(sides)
        ds, dt = row["dec_side"], row["dec_proper_ns"]
        if (len(ds) != len(dt) or len(set(ds)) != len(ds)
                or any(s not in sides for s in ds)):
            malformed += 1
            continue
        dec = dict(zip(ds, dt))
        for rank, side in enumerate(sides):
            vals = [row[k][side] for k in ("q_charged_proper_ns", "q_charged_quad_ns",
                    "q_charged_left_ns", "q_charged_steps", "q_charged_bad_steps")]
            if not np.all(np.isfinite(vals)) or min(vals) < 0 or vals[3] < 1:
                malformed += 1
                continue
            g4, q, l, _, bad = vals
            bad_steps += int(bad)
            if side not in dec:
                censored += 1
                key = str(int(row["q_reason"][side]))
                reasons[key] = reasons.get(key, 0) + 1
                continue
            t = float(dec[side])
            if not np.isfinite(t) or t < 0:
                malformed += 1
                continue
            clock.append(abs(t-g4)/tau_ns)
            quad.append(abs(t-q)/tau_ns)
            left.append(abs(t-l)/tau_ns)
            pools["first_charged" if rank == 0 else "second_charged"].append(t/tau_ns)
    missing = max(0, expected_events-len(seen))
    def summary(v):
        return {"p99": float(np.quantile(v, .99)), "max": float(max(v))} if v else None
    d = {"events": len(seen), "expected_events": expected_events, "missing_events": missing,
         "charged_endpoints": endpoints, "decays": len(clock), "censored": censored,
         "censor_reasons": reasons, "malformed_records": malformed, "invalid_steps": bad_steps,
         "clock_error_over_ctau": summary(clock), "quadrature_error_over_ctau": summary(quad),
         "left_rule_error_over_ctau": summary(left), "mean_equivalence_margin": margin}
    # Avoid a biased KS test on only observed decays. No censoring accepted by this gate.
    if malformed or bad_steps or len(seen) != expected_events or not clock:
        d["status"] = "FAIL_INPUT"
    elif censored:
        d["status"] = "INCOMPLETE_CENSORING"
    elif max(clock) > 1e-6 or np.quantile(quad, .99) > .01 or max(quad) > .05:
        d["status"] = "FAIL_CLOCK_CLOSURE"
    else:
        # DY tests each sign separately, so the two endpoints of one event are not
        # treated as independent observations. Bonferroni within this benchmark.
        active = {k: v for k, v in pools.items() if v}
        d["exponential"] = {k: exponential_check(v, margin, .01/len(active))
                            for k, v in active.items()}
        statuses = [v["status"] for v in d["exponential"].values()]
        d["status"] = ("FAIL_DECAY_LAW" if "FAIL" in statuses else
                       "PASS" if all(s == "PASS" for s in statuses) else "INCONCLUSIVE")
    return d


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root")
    p.add_argument("--events", type=int, required=True, help="number of requested independent events")
    p.add_argument("--channel", choices=["dy", "w"], required=True)
    p.add_argument("--ctau-mm", type=float, required=True)
    p.add_argument("--margin", type=float, default=.05)
    args = p.parse_args()
    import uproot
    import awkward as ak
    with uproot.open(args.root) as f:
        tree = f["events"]
        missing = sorted(set(FIELDS)-set(tree.keys()))
        if missing:
            raise SystemExit("Required branches missing (rebuild transport): "+", ".join(missing))
        rows = (row for batch in tree.iterate(list(FIELDS), library="ak", step_size="20 MB")
                for row in ak.to_list(batch))
        report = audit(rows, args.events, args.channel, args.ctau_mm, args.margin)
    print(json.dumps(report, indent=2, allow_nan=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
