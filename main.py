"""Last Slice, One Line — entry writer (final).

Lane B: the last slice bills the polite lie of whoever shut the lid
saying some version of "save it for someone", and answers with
concrete evidence from its night. The punch names who "someone" is.

Writes the single entry line to /output/entry.txt (falling back to
./entry.txt when /output is not writable) and prints the line with
its exact character count.
"""

from pathlib import Path

# Winning line, assembled from named fragments.
# SPEAKER + LID_LIE carry the v1 frame (explicit slice voice, the lid
# shut at a stated hour, the polite "for someone" promise). EVIDENCE
# sharpens the night's proof (fridge-light count + oil stain), and
# PUNCH names who "someone" actually is, landing at the very end.
SPEAKER = "I'm the last slice: "
LID_LIE = "you shut the lid at 2:14 'for someone' — "
EVIDENCE = "nine fridge lights and one oil stain later, "
PUNCH = "someone is Tuesday's trash man."

FRAGMENTS = (SPEAKER, LID_LIE, EVIDENCE, PUNCH)
TARGET = 136

LIMIT = 140


def check(line: str) -> int:
    """Return the exact character count, asserting the entry rules."""
    assert isinstance(line, str), "candidate must be a string"
    assert "\n" not in line and "\r" not in line, "candidate must be one line"
    assert line == line.strip(), "no leading/trailing whitespace"
    count = len(line)
    assert count <= LIMIT, f"candidate too long: {count} > {LIMIT}"
    return count


def assemble() -> str:
    """Join the named fragments and verify the arithmetic target."""
    fragment_total = sum(len(fragment) for fragment in FRAGMENTS)
    assert fragment_total == TARGET, (
        f"fragment lengths sum to {fragment_total}, target is {TARGET}"
    )
    line = "".join(FRAGMENTS)
    count = check(line)
    assert count == TARGET, f"assembled line is {count} chars, target {TARGET}"
    return line


def write_entry(line: str) -> Path:
    """Write the one-line entry, preferring /output/entry.txt."""
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        path = output_dir / "entry.txt"
        path.write_text(line + "\n", encoding="utf-8")
        return path
    except OSError:
        path = Path("entry.txt")
        path.write_text(line + "\n", encoding="utf-8")
        return path


def main() -> None:
    line = assemble()
    path = write_entry(line)
    print(line)
    print(f"[{len(line)} chars] written to {path}")


if __name__ == "__main__":
    main()
