"""The Funniest One-Line Text From Your Cat at 3 A.M.

Writes one line of text to /output/entry.txt (falling back to
./entry.txt when /output is not writable). Deterministic: the same
line every run, chosen in STUDY.md from 30 scored candidates.
"""

from pathlib import Path

ENTRY = (
    "wake up. i licked the butter and smoothed it back down. "
    "you'll never know which part"
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be empty or only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
        written = primary
    except OSError:
        written = Path("entry.txt")
        written.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back what the gate will read: UTF-8, one line, 1-120 chars.
    read_back = written.read_text(encoding="utf-8").rstrip("\n")
    assert read_back == ENTRY, "written entry does not match ENTRY"
    assert 1 <= len(read_back) <= 120, "written entry outside 1-120 chars"


if __name__ == "__main__":
    main()
