"""Emit the one line Mom sends the moment she learns to text."""

import os

TEXT = (
    "HI LOVE, IT'S MOM. WHY IS IT SHOUTING? ALSO I TOLD THE FAMILY "
    "CHAT ABOUT YOUR RASH BY MISTAKE. SORRY. LOVE, MOM"
)
DEFAULT_PATH = "/output/entry.txt"


def write_entry(path):
    # Refuse to emit anything the 1-120 character, non-blank gate rejects.
    if not TEXT.strip() or len(TEXT) > 120:
        raise SystemExit(f"bad entry length: {len(TEXT)}")
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    write_entry(os.environ.get("ENTRY_OUTPUT", DEFAULT_PATH))
