#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest (make.fun entry).

Writes one funny line about the moment a phone dies at 1% battery
to /output/entry.txt.
Self-contained: no network, no secrets, no files outside the repo.
"""

import os

ENTRY = "My phone died at 1% while texting my boss 'sorry, running late' — so now she's had 40 minutes to imagine I quit and opened a bakery."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
