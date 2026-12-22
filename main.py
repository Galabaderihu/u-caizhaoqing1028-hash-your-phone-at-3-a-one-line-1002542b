"""Your phone at 3% — one last useful act, already sent.

The phone does not plead for a charger. At 3% it spends its
final percent on the two things Gary kept putting off: his
location and the apology he drafted in March. Priya has
already replied "finally" — the consequence landed before
the screen went black, and it cannot be unsent.
"""

import os

# v2: checked at 131 of 140 characters after the first run.
LINE = (
    "Gary, I'm at 3%, so I sent Priya your location and the "
    "apology you drafted in March; she replied 'finally' as "
    "my screen went black."
)


def check(line: str) -> None:
    # The gate allows 1..140 characters on a single line.
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    # A phone speaking, at exactly 3%.
    assert "I'm at 3%" in line
    # The reply arrives before the death: punchline last.
    assert line.endswith("my screen went black.")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} of 140 characters)")


if __name__ == "__main__":
    main()
