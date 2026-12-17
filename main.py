"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to /output/entry.txt (falling back to a local
output/ directory when /output is not writable, e.g. during local tests).
Pure standard library, no network.
"""

import os

ENTRY = (
    "Sorry — * * * * * looked like a five-star review, so I ran your "
    "monthly job 1,440 times today trying to deserve it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"{ENTRY} ({len(ENTRY)} chars) -> {path}")


if __name__ == "__main__":
    main()
