"""Just One More Dependency: one-line excuse entry."""

from pathlib import Path

ENTRY = (
    "Just one more: my last dependency got archived in 2019 and "
    "named this package as its heir, and I don't argue with the dead."
)


def validate(entry: str) -> str:
    """Return the entry if it is one line of 1 to 200 characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1 to 200 characters, got {len(entry)}")
    return entry


def write_entry(entry: str) -> Path:
    """Write to /output/entry.txt, falling back beside this file."""
    text = validate(entry) + "\n"
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(text, encoding="utf-8")
        return fallback


if __name__ == "__main__":
    destination = write_entry(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {destination}")
