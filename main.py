"""One-line review of my own life in 2026, written to /output/entry.txt."""

import os

ENTRY = (
    "Rating: ★★☆☆☆ — I went to 41 weddings in 2026 as somebody's "
    "plus-one; by December the place cards just called me Guest."
)


def validate(entry: str) -> str:
    """Guard the gate: UTF-8 text, 1-200 characters, one line, not blank."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry is {len(entry)} characters, gate allows 1-200")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
