"""Create a fresh CLI lab from the pilot passage and its reviewed Lean edition."""
import argparse
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def main():
    project = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lab", type=Path, default=project / "analysis.lab")
    target = parser.parse_args().lab.resolve()
    ledger = (project / "PILOT.md").read_text(encoding="utf-8")
    edition = (project / "EinsiedlerWieser/Quadratur.lean").read_text(encoding="utf-8")
    with TemporaryDirectory(dir=target.parent) as tmp:
        staged = Path(tmp, "pilot.lab")
        cli = [sys.executable, "-m", "mitty", "--lab", str(staged)]
        passage = Path(tmp, "Quadratur-pp2-3.md")
        passage.write_text(f"{ledger}\n\n```lean\n{edition}```\n", encoding="utf-8")
        subprocess.run([*cli, "init", str(passage)], cwd=project.parents[1], check=True)
        subprocess.run(
            [*cli, "add-agent", "Source reviewer", "--provider", "openai", "--model", "gpt-4.1",
             "--role", "Review the supplied German source passage against its Lean edition. Preserve "
             "commentary, statement meaning, and printed proof steps. Identify precise open "
             "obligations and respect the page boundary."],
            cwd=project.parents[1], check=True,
        )
        # Publish the complete database only if the destination is still free.
        target.hardlink_to(staged)
    print(f"Pilot lab ready at {target}")


if __name__ == "__main__":
    main()
