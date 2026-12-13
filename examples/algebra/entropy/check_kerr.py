"""Replay the standalone Kerr proofs without launching workers or updating the ledger."""

import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory

from mitty import kernel
from .targets import Y4


MODULE = "KerrEntropy"
THEOREMS = (
    "KerrEntropy.appendixC",
    "KerrEntropy.bracket_pos",
    "KerrSharp.sharp",
    "KerrPole.bound",
    "KerrPole.sharp_constants",
    "KerrPole.pole",
    "KerrGeometry.angular",
    "KerrGeometry.area_law",
    "KerrGeometry.temperature",
    "KerrGeometry.horizon",
    "KerrGeometry.realize",
    "KerrGeometry.physical_bound",
    "KerrSensitivity.alternative",
    "KerrSensitivity.ordered",
    "KerrSensitivity.opposite",
    "KerrSensitivity.alternative_bound",
)


def replay(module, theorems, proposal):
    source = Path(__file__).with_name(module + ".lean").read_text()
    paths = kernel.package_paths()
    print(kernel.TOOLCHAIN, "mathlib", kernel.pinned_packages()["mathlib"])
    print(module, "SHA-256", hashlib.sha256(source.encode()).hexdigest())
    with TemporaryDirectory() as tmp:
        directory = Path(tmp)
        warnings = kernel.lean(directory, module, source, paths, compile_module=True)
        if warnings.strip():
            print(warnings.strip())
        # Require the compiled theorem to inhabit the proposal used by the paper runner.
        kernel.lean(directory, "CheckTarget", f"import {module}\n"
                    f"example : {proposal.strip()} := {theorems[0]}\n", paths)
        for theorem in theorems:
            report = kernel.audit(directory, module, theorem, paths)
            print(theorem, "passed with", ", ".join(report["axioms"]), flush=True)


def main():
    replay(MODULE, THEOREMS, Y4)


if __name__ == "__main__":
    main()
