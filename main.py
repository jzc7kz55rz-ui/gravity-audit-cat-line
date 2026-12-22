"""Deliver the cat's official statement about the vase.

The cat accepts no responsibility; gravity has been notified.
"""

import pathlib as _pathlib

# Testimony from the only witness, who is also, technically, the suspect.
STATEMENT = (
    "I didn't knock it over; I conducted a surprise gravity audit, and "
    "frankly, your vase failed with a level of drama I found unprofessional."
)
CAP = 280


def sworn_statement() -> str:
    """Verify the statement fits before it goes on record."""
    words = STATEMENT.strip()
    if not words or len(words) > CAP:
        raise ValueError("statement rejected by the gate")
    return words


def file_report() -> None:
    """File the cat's report in the output directory."""
    folder = _pathlib.Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        report = folder / "entry.txt"
    except OSError:
        report = _pathlib.Path("entry.txt")
    report.write_text(sworn_statement(), encoding="utf-8")


if __name__ == "__main__":
    file_report()
