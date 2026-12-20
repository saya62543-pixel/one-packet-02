"""Entry generator for the one-packet noodle improvement bounty.

The program writes a single, self-contained serving suggestion to a
text file. When the judging environment provides an ``/output``
directory, the entry is placed there; otherwise it is written next
to this script so the result can be inspected locally.
"""

from pathlib import Path


ENTRY = (
    "Off the heat, fold a beaten egg through the steaming noodles "
    "so residual warmth sets it into silky, carbonara-like ribbons "
    "that cling glossily to every savory strand."
)


def output_path() -> Path:
    """Return where the entry file should be written."""
    output_dir = Path("/output")
    if output_dir.is_dir():
        return output_dir / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    """Validate the entry and write it with a trailing newline."""
    # Collapse any accidental runs of whitespace (including newlines)
    # so the output is always exactly one clean line.
    entry = " ".join(ENTRY.split())
    assert 1 <= len(entry) <= 180, "entry must be 1-180 characters"
    assert entry == ENTRY.strip(), "entry must not need whitespace fixes"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    # A single sentence: one terminal full stop and no earlier ones.
    assert entry.endswith("."), "entry must end with a full stop"
    assert entry.count(".") == 1, "entry must be a single sentence"
    destination = output_path()
    destination.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
