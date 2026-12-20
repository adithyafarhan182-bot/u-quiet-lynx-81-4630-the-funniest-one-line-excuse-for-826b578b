"""Write a one-line excuse for forgetting a birthday."""

from pathlib import Path

ENTRY = (
    "I didn't forget your birthday — I delegated it to Future Me, "
    "and he's just been fired for gross incompetence."
)


def write_entry(path="/output/entry.txt"):
    """Write the single-line entry, creating its folder if needed."""
    text = " ".join(ENTRY.split())
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")
    return text


if __name__ == "__main__":
    write_entry()
