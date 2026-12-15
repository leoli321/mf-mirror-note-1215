"""One bathroom-mirror note, written to /output/entry.txt.

Stdlib only. Deterministic: same single line every run.
"""

from pathlib import Path

NOTE = (
    "Made you coffee, but I drank it first — I know. "
    "House rules: coffee first, apology later. "
    "You're welcome either way."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 140, f"note is {len(NOTE)} chars, outside the gate"
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
