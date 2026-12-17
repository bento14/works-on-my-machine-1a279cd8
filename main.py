"""Works on My Machine: the funniest one-line AI excuse (v2).

The gate wants /output/entry.txt as UTF-8 text of 1-280 characters.
v1's abstract context-window gag ranked 1186 in round 1, so v2
confesses the concrete setup instead: the uncommitted file, the
.env, and the bad decisions the one-line README is summarizing.
This program assembles the confession from its beats, runs a
genuine second editing pass (tightening + gate validation), and
writes exactly one line.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280

# Beat one is the real setup nobody can reproduce; beat two is the
# confession that the README line is just its summary.
BEATS = (
    "Full setup was my uncommitted final_v2_REAL.py, my .env, "
    "and my exact bad decisions",
    'so I summarized it as "works on my machine."',
)


def compose() -> str:
    draft = " — ".join(BEATS)
    # Second editing pass: collapse any double spaces introduced by
    # beat assembly, keep the dash turn intact, and validate against
    # the gate before anything is written.
    line = " ".join(draft.split())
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
