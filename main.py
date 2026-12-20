"""One Packet, One Genius Upgrade.

Writes one original sentence (167 characters) naming the single
best upgrade for a packet of instant noodles to /output/entry.txt:
a spoonful of Kewpie mayo whisked with the seasoning and hot
noodle water into a silky sauce that coats every strand.
"""

import os

ENTRY = (
    "Whisk a spoonful of Kewpie mayo with the seasoning and hot "
    "noodle water into a silky sauce, then toss the noodles through "
    "it until every strand gleams rich and creamy."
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
