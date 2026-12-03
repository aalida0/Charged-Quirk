#!/usr/bin/env python3
"""Check HepMC3 ASCII event count, weights, units and quirk endpoints."""
import argparse
import ast
from collections import Counter
import math
import re
from pathlib import Path

CHANNELS = {
    "doublet": [(-9900802, 9900802), (-9900812, 9900812),
                (-9900812, 9900802), (-9900802, 9900812)],
    "triplet": [(-9900822, 9900822), (-9900842, 9900842),
                (-9900832, 9900822), (-9900822, 9900832),
                (-9900842, 9900832), (-9900832, 9900842)],
}
IDS = {9900802, 9900812, 9900822, 9900832, 9900842}

def check(path, expected, rep, mass):
    allowed = {tuple(sorted(c)) for c in CHANNELS[rep]}
    counts = Counter()
    seen = 0
    event = None
    footer = False
    header = False

    def finish(ev):
        if ev is None:
            return
        assert ev["units"] == ("GEV", "MM"), f"Wrong units: {ev}"
        assert ev["weights"], "Missing or non-finite event weights"
        ids = tuple(sorted(ev["ids"]))
        assert ids in allowed, f"Unexpected final quirk pair: {ids}"
        counts[ids] += 1

    with path.open() as stream:
        for line in stream:
            if line.startswith("HepMC::Asciiv3-START_EVENT_LISTING"):
                header = True
            if line.startswith("HepMC::Asciiv3-END_EVENT_LISTING"):
                footer = True
            fields = line.split()
            if not fields:
                continue
            if fields[0] == "E":
                finish(event)
                seen += 1
                event = dict(ids=[], units=None, weights=False)
            elif event is None:
                continue
            elif fields[0] == "U":
                event["units"] = tuple(fields[1:])
            elif fields[0] == "W":
                event["weights"] = len(fields) > 1 and all(math.isfinite(float(x)) for x in fields[1:])
            elif fields[0] == "P":
                if len(fields) != 10:
                    raise ValueError(f"Unexpected HepMC3 particle record: {line}")
                pid, status = int(fields[3]), int(fields[9])
                if abs(pid) in IDS and status == 1:
                    if not math.isclose(float(fields[8]), mass, rel_tol=1e-5, abs_tol=0.01):
                        raise ValueError(f"Unexpected final quirk mass: {line}")
                    event["ids"].append(pid)
    finish(event)
    assert header and footer, "Missing HepMC3 start/end markers"
    assert seen == expected, f"Expected {expected} events, got {seen}"
    print(f"PASS: {seen} HepMC3 events, GeV/mm, finite weights, two expected final quirks per event")
    for pair, n in sorted(counts.items()):
        print(pair, n)
    print(f"Observed production channels: {len(counts)}/{len(allowed)}")
    return counts

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("hepmc", type=Path)
    p.add_argument("expected", type=int)
    p.add_argument("jo", type=Path)
    a = p.parse_args()
    match = re.fullmatch(r"mc\.MGPy8EG_A14NNPDF23LO_Quirk(Doublet|Triplet)_m([1-9][0-9]*)\.py", a.jo.name)
    settings = {"MASS": int(match[2])} if match else {}
    for node in ast.parse(a.jo.read_text()).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            key = node.targets[0].id
            if key == "REP" or (key == "MASS" and not match):
                settings[key] = ast.literal_eval(node.value)
    if match and settings["REP"] != match[1].lower():
        raise ValueError("Filename and JO representation disagree")
    check(a.hepmc, a.expected, settings["REP"], settings["MASS"])

if __name__ == "__main__":
    main()
