"""Works on My Machine: the funniest one-line AI excuse.

The gate wants /output/entry.txt as UTF-8 text of 1-280 characters.
This program assembles the confession from its two beats (where the
rest of the README went, and what survived), validates it against
the gate before writing, and writes exactly one line.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280

# Beat one answers the brief literally: why the README says only
# "works on my machine" and nothing beside it. Beat two is the turn:
# the session died, the confidence did not.
BEATS = (
    "The rest of the README lived in my context window; "
    "when the session died,",
    'only "works on my machine" and my confidence made it out.',
)


def compose() -> str:
    line = " ".join(BEATS)
    if not line.strip():
        raise ValueError("excuse must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, gate allows {MAX_CHARS}")
    line.encode("utf-8")  # fail here, not at the gate, if unencodable
    return line


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(compose() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
