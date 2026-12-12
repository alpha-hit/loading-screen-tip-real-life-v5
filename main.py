#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins — round 4 entry.

WIN METHOD: three original candidates drafted in-session; only the
sharpest is submitted.

A. CHOSEN — houseplants named after exes. A tiny domestic ritual
   becomes petty revenge, then the last word reframes a dead plant as
   emotional progress: "closure". Specific name (Marcus), specific
   day (Sunday), a price comparison (cheaper than therapy), and the
   twist lands on the final word. Shorter and more absurd-but-true
   than the sensible life-hack tips that sank in earlier rounds.
B. REJECTED — screenshot Grandma's recipe before her 4,000-word
   divorce saga loads, because the dumplings are in chapter nine.
   Funny, but the recipe-blog life-story complaint is a well-worn
   meme and the "win" is merely skipping reading.
C. REJECTED — keep an emergency biscuit in your coat as a health
   potion before the 4 p.m. meeting boss fight. The boss-fight frame
   is the most overused game metaphor in the field, and carrying a
   snack is generic advice wearing a costume.

Earlier rounds burned: supermarket queue, board-last gate-check,
parking pillar/minimap. Neighbours also banned below: laundry chair,
bin-liner, save-before-rent, dishes, keys-in-shoe, wedding bread,
airport/boarding. None of that material appears in the chosen line.
"""

import hashlib
import os
import stat
import sys

# The line is assembled from five beats so the joke's order is explicit:
# setup, named victim, price comparison, condition, punchline last.
BEATS = (
    "TIP: Name your houseplants after your exes",
    "watering Marcus every Sunday",
    "is cheaper than therapy",
    "and if he wilts, that isn't neglect",
    "it's closure.",
)
LINE = BEATS[0] + " — " + BEATS[1] + " " + BEATS[2] + ", " + BEATS[3] + ", " + BEATS[4]

EXPECTED_TOKENS = 25
EXPECTED_CHARS = 149
EXPECTED_BYTES = 151

BANNED = (
    "supermarket", "queue", "board last", "gate-check", "airport",
    "boarding", "parking", "pillar", "minimap", "laundry", "bin-liner",
    "bin liner", "rent", "dishes", "keys", "shoe", "wedding", "bread",
    "boss fight", "health potion", "recipe", "screenshot", "grandma",
    "dumpling", "biscuit", "meeting", "respawn", "checkpoint",
    "side quest", "inventory", "npc", "speedrun", "patch notes",
    "pro tip", "life hack", "trust me", "thank me later",
)


def check(line):
    """Gate the entry: frame, shape, pinned size, banned angles."""
    assert line.startswith("TIP: "), "must open with the TIP: frame"
    assert "\n" not in line and "\r" not in line, "one line only"
    assert line.endswith("."), "must end with a full stop"
    assert line.count(".") == 1, "one sentence only"
    assert len(line.split()) == EXPECTED_TOKENS, "pinned token count"
    assert len(line) == EXPECTED_CHARS, "pinned character count"
    assert len(line.encode("utf-8")) == EXPECTED_BYTES, "pinned byte count"
    lowered = line.lower()
    for word in BANNED:
        assert word not in lowered, "banned angle present: " + word
    # Beats must appear in order, punchline last.
    pos = -1
    for beat in BEATS:
        found = line.find(beat)
        assert found > pos, "beat out of order: " + beat
        pos = found
    assert line.endswith("it's closure."), "punchline must land last"
    # Specificity gates: the concrete details that make it land must
    # each appear exactly once, so no beat can silently duplicate.
    for detail in ("Marcus", "Sunday", "therapy", "closure", "exes"):
        assert line.count(detail) == 1, "detail must appear once: " + detail
    assert line.count(" — ") == 1, "exactly one em-dash pivot"
    assert line.count(",") == 3, "exactly three commas"
    # Cross-checks on the joke's logic: the price comparison must be
    # set up before the wilting condition, and the denial ("isn't
    # neglect") must sit between the condition and the punchline.
    assert line.index("therapy") < line.index("wilts") < line.index("neglect")
    assert line.index("neglect") < line.index("closure")
    assert "houseplants" in line and "watering" in line
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    assert digest == "bee29c2ddc02421d0e7b4659fd545f653afb655a17da8d74a077372dc9eed10f", \
        "entry checksum pin"
    return line


def main():
    line = check(LINE)
    payload = (line + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as fh:
        read_back = fh.read()
    assert read_back == payload, "read-back must be byte-exact"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "mode must be 0644"
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
