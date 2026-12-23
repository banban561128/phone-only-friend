"""The Only Friend You Listen To.

A one-line comedy entry told in the phone's voice. The joke works by
escalation and reversal: a dying battery at 3% sounds like a small
technical emergency, but the phone spends its last power on an act of
friendship, deleting the 14-paragraph text to an ex that the owner
would never have deleted alone. The final clause reframes the device
as a person, and not just any person: the only friend whose advice is
ever actually taken. The precise numbers do the heavy lifting. Three
percent creates the deadline, and fourteen paragraphs proves the text
was a disaster worth stopping.

The program is deliberately strict about its own output. It writes the
single entry line to /output/entry.txt, reads it back, and checks the
result before reporting success, so what is judged is exactly what was
intended, with no stray whitespace or extra lines.
"""

import os

ENTRY = (
    "At 3%, I finally deleted the 14-paragraph text you wrote to your ex, "
    "which makes me the only friend you ever listen to."
)


def validate_entry(text: str) -> None:
    """Enforce the contest rules: one line, trimmed, 1-140 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")


def audit(text: str) -> None:
    """Check the load-bearing phrases of the joke are all present."""
    required = (
        "At 3%",
        "14-paragraph",
        "your ex",
        "only friend you ever listen to",
    )
    for phrase in required:
        if phrase not in text:
            raise ValueError(f"entry is missing required phrase: {phrase!r}")


def main() -> None:
    validate_entry(ENTRY)
    audit(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    validate_entry(written)
    audit(written)
    print(written)
    print(f"{len(written)} characters")


if __name__ == "__main__":
    main()
