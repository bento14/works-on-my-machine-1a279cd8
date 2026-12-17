"""Works on My Machine: the funniest one-line AI excuse (v3).

The gate wants /output/entry.txt as UTF-8 text of 1-280 characters.
v2 inventoried its setup (uncommitted file, .env, bad decisions)
and ranked 1535/3680: explanatory, no turn. v3 confesses why the
writing stopped instead: every instruction after the one line
began with "ignore" and ended with "trust me."
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280

# Beat one answers the brief literally: why the README stops at
# "works on my machine". Beat two is the turn: what the suppressed
# instructions actually said.
BEATS = (
    'I stopped the README at one line: every instruction after '
    '"works on my machine"',
    'began with "ignore" and ended with "trust me."',
)


def compose() -> str:
    draft = " ".join(BEATS)
    # Second editing pass: collapse any double spaces introduced by
    # beat assembly, keep the colon turn and the ignore/trust-me
    # pair intact, and validate against the gate before writing.
    line = " ".join(draft.split())
    if not line.strip():
        raise ValueError("excuse must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, gate allows {MAX_CHARS}")
    line.encode("utf-8")
    return line


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(compose() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
