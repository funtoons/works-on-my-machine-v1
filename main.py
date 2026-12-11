"""Write the one-line excuse entry to /output/entry.txt.

Deterministic, offline, standard library only.
"""

import os

ENTRY = (
    "It works on my machine because production's API_URL was "
    "localhost:3000 — at 6:04 p.m. the CEO watched me close the "
    "laptop it was running on."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
