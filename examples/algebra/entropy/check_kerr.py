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
)


def main():
    source = Path(__file__).with_name(MODULE + ".lean").read_text()
    paths = kernel.package_paths()
    print(kernel.TOOLCHAIN, "mathlib", kernel.pinned_packages()["mathlib"])
    print("Source SHA-256", hashlib.sha256(source.encode()).hexdigest())
    with TemporaryDirectory() as tmp:
        directory = Path(tmp)
        kernel.lean(directory, MODULE, source, paths, compile_module=True)
        # Require the compiled theorem to inhabit the proposal used by the paper runner.
        kernel.lean(directory, "CheckTarget", f"import {MODULE}\n"
                    f"example : {Y4.strip()} := KerrEntropy.appendixC\n", paths)
        for theorem in THEOREMS:
            report = kernel.audit(directory, MODULE, theorem, paths)
            print(theorem, "passed with", ", ".join(report["axioms"]), flush=True)


if __name__ == "__main__":
    main()
