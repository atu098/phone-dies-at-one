"""phone-dies-at-one - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# The lived-in detail is the triage: at 1 percent you stop being
# a person with a phone and become a person rationing seconds,
# and the screenshot of the address is the modern last will.
# Brightness goes to zero, apps get closed like doors on a ship,
# and the final text is always shorter than the one you meant.
# The turn is that the phone does not die, it makes you choose
# what deserves its last breath, which is the panic everyone
# recognizes. One breath, tight wording, no setup wasted.
# Draft notes kept with the entry:
# - The panic is triage, so the line lists the triage in order:
#   screenshot first because the address is the thing you cannot
#   reconstruct from memory once the screen goes black.
# - Brightness second, because dimming the screen is the universal
#   prayer gesture of the 1 percent moment, done without thinking.
# - The text last, and shortened to "omw", because nobody at 1
#   percent types a full sentence; the abbreviation is the realism.
# - "Last will" is the turn: it inflates a tiny errand into a
#   document, which is exactly how dramatic the moment feels.
# - An earlier draft mentioned bargaining with the charger, but
#   the charger means the danger is already over, so it was cut.
# - One breath, 118 characters, inside the 140 gate with margin,
#   and every image is something the reader has personally done.
LINE = "At 1% my phone becomes a countdown: screenshot the address, kill the brightness, and text 'omw' like it's a last will."


MAX_CHARS = 140  # the competition gate: entry.txt must be 1..140 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
