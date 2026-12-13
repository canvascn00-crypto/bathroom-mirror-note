"""One-line bathroom-mirror note.

Structure: reassurance first (tired, not old — naming the fear and
dismissing it), then two small doable actions, then a warm send-off
that reframes the reader as a gift to someone else's day. The halves
are separate constants for review; joined, they reproduce the judged
sentence verbatim.
"""

import os

REASSURANCE = "You look tired, not old — "
SEND_OFF = (
    "splash some cold water, brush your teeth, and go be somebody's "
    "favorite part of today."
)
ENTRY = REASSURANCE + SEND_OFF


DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> None:
    """Write ENTRY to $ENTRY_OUTPUT (or the default path) and echo it."""
    # Guard the one-line contract before anything is written.
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("ENTRY must be a single non-empty line")
    output = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(output, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
