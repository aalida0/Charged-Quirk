#!/usr/bin/env python3
"""Copy the current public UFOs and replace colliding PDG IDs for AF generation."""
from pathlib import Path
import re
import shutil
import subprocess

source = Path.home() / "charged-quirks-sim" / "models"
target = Path.home() / "QuirkGeneration" / "models"
mapping = {
    "Doublet": {"9000211": "9900802", "9000212": "9900812"},
    "Triplet": {"9000111": "9900822", "9000112": "9900832", "9000113": "9900842"},
}
revision = subprocess.check_output(
    ["git", "-C", str(source.parent), "rev-parse", "HEAD"], text=True
).strip()
for rep, ids in mapping.items():
    name = f"Dirac{rep}EW_FR_NLO_UFO"
    src, dst = source / name, target / name
    assert (src / "particles.py").is_file(), src
    pattern = re.compile(r"(?<!\d)(" + "|".join(ids) + r")(?!\d)")
    original = (src / "particles.py").read_text()
    assert all(re.search(r"pdg_code\s*=\s*" + old + r"\b", original) for old in ids), src
    if dst.exists():
        raise SystemExit(f"{dst} already exists; move it aside before preparing fresh models")
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    for path in dst.rglob("*.py"):
        text = path.read_text()
        updated = pattern.sub(lambda m: ids[m.group()], text)
        compile(updated, str(path), "exec")
        path.write_text(updated)
    assert not any(pattern.search(p.read_text()) for p in dst.rglob("*.py"))
    (dst / "SOURCE_REVISION.txt").write_text(revision + "\n" + str(ids) + "\n")
    print(dst, ids, revision)
