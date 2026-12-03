#!/usr/bin/env python3
"""Export accepted EVNT records to HepMC ASCII, without another shower."""
import argparse
from pathlib import Path
import sys

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if not args.input.is_file() or args.output.exists():
        parser.error("Input EVNT must exist and output must not already exist")
    from AthenaConfiguration.AllConfigFlags import initConfigFlags
    from AthenaConfiguration.MainServicesConfig import MainServicesCfg
    from AthenaPoolCnvSvc.PoolReadConfig import PoolReadCfg
    from AthenaConfiguration.ComponentFactory import CompFactory

    flags = initConfigFlags()
    flags.Input.Files = [str(args.input.resolve())]
    flags.Exec.MaxEvents = -1
    flags.Concurrency.NumThreads = 0
    flags.Concurrency.NumConcurrentEvents = 0
    flags.lock()
    cfg = MainServicesCfg(flags)
    cfg.merge(PoolReadCfg(flags))
    cfg.addEventAlgo(CompFactory.WriteHepMC(
        "QuirkHepMCWriter",
        McEventKey="GEN_EVENT",
        OutputFile=str(args.output.resolve()),
        Format="hepmc3",
        Units="GEVMM",
        Precision=16,
    ))
    return 0 if cfg.run().isSuccess() else 1

if __name__ == "__main__":
    sys.exit(main())
