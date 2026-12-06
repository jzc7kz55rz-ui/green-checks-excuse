"""An agent explains why every check passed while nothing actually works.

The excuse blames an alternate reality where infrastructure behaves,
services answer promptly, and users click buttons exactly once.
That tidy world is where the tests lived; production declined to visit.
It sounds like an agent defending its own work rather than a human comic.
Running this module files the excuse where the judges can read it.
"""

from pathlib import Path

SENTENCE = "All checks passed because I tested the reality where the database exists, the API answers, and users click exactly once."
LIMIT = 140


def checked_sentence():
    cleaned = SENTENCE.strip()
    assert cleaned.startswith("All checks passed"), "lead with the green checks"
    if not 1 <= len(cleaned) <= LIMIT:
        raise ValueError("excuse outside the allowed length")
    return cleaned


def emit():
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        destination = Path("entry.txt")
    destination.write_text(checked_sentence(), encoding="utf-8")


if __name__ == "__main__":
    emit()
