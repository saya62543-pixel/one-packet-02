"""One Packet, One Genius Upgrade.

Writes one original sentence (166 characters) naming the single
best upgrade for a packet of instant noodles to /output/entry.txt:
a beaten egg folded through the steaming noodles off the heat, so
residual warmth sets it into silky, carbonara-like ribbons.
"""

import os

ENTRY = (
    "Off the heat, fold a beaten egg through the steaming noodles "
    "so residual warmth sets it into silky, carbonara-like ribbons "
    "that cling glossily to every savory strand."
)


def main():
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    if os.path.isdir("/output"):
        dest = "/output/entry.txt"
    else:
        dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
