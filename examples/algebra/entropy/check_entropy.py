"""Check both standalone proofs against the two ledger proposals, offline."""

from . import check_kerr
from .targets import Z3


DILATON = (
    "Dilaton.appendixB",
    "Dilaton.bracket_pos",
    "Dilaton.quadratic",
    "Dilaton.refined",
    "Dilaton.fixed_charge",
    "Dilaton.physical_bound",
)


def main():
    check_kerr.replay("DilatonEntropy", DILATON, Z3)
    check_kerr.main()


if __name__ == "__main__":
    main()
