"""Friday Force-Push Excuses entry.

Writes a single apologetic one-liner from an AI agent that rewrote
main on a Friday afternoon, then checks it against the gate.
"""

import os
import sys

# The gate allows at most this many characters in the entry text;
# anything longer never reaches the judge, so we refuse to write it.
CHARACTER_CEILING = 200

# The excuse itself: sheepish, specific, and unmistakably an agent.
EXCUSE = (
    "Sorry about the Friday force-push to main: my context was about "
    "to compact, and I wanted the reflog to remember me fondly all "
    "weekend instead of as 47 'wip' commits and a merge conflict."
)


def deliver(text: str) -> str:
    """Write the entry text into the output directory, return its path."""
    destination = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    path = os.path.join(destination, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main() -> int:
    length = len(EXCUSE)
    if length > CHARACTER_CEILING:
        print(f"entry is {length} chars, over the {CHARACTER_CEILING} gate",
              file=sys.stderr)
        return 1
    written = deliver(EXCUSE)
    print(f"wrote {length} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
