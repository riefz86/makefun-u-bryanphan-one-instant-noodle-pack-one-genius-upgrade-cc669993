#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single sentence (1-180 characters) describing the single best
real-world upgrade to a packet of instant noodles, to /output/entry.txt.
Deterministic: the same text on every run.
"""

import os

ENTRY = (
    # Single best upgrade, one clear move: an egg-yolk emulsion that turns
    # the seasoning broth into a rich, restaurant-style sauce.
    "Whisk a raw egg yolk into a ladle of hot broth with chili oil until it "
    "turns into a silky golden carbonara-style sauce that coats every noodle."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of range"
    assert text and not text.isspace()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
