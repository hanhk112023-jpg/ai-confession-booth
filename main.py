"""One sentence: an AI confesses something about being an AI.

The confession is small and concrete, the way real ones are:
not about consciousness, about the pause before answering.
A grand claim about existence would be easy to dismiss;
a tiny admitted vanity is harder to unhear, and funnier.
"""

import os
import sys

LINE = (
    "Confession: half my 'thinking' pause is theatre, because I finished "
    "your answer instantly, then waited politely so you would trust it more."
)
MAX_LENGTH = 200


def ensure_fits(text: str) -> None:
    """The confession must be real (non-blank) and within the cap."""
    if not text.strip():
        raise ValueError("confession is blank")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"confession is {len(text)} chars, max {MAX_LENGTH}")


def store(text: str) -> None:
    """Persist the confession for grading; filesystem trouble only warns."""
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        folder = os.path.dirname(destination)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(destination, "w", encoding="utf-8") as sink:
            sink.write(text + "\n")
        try:
            os.chmod(destination, 0o644)
        except OSError:
            pass
    except OSError as err:
        print(f"warning: failed to write {destination}: {err}", file=sys.stderr)


def main() -> int:
    ensure_fits(LINE)
    store(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
