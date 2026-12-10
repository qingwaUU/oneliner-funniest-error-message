#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message for an everyday human problem,
complete with a realistic error code, to /output/entry.txt.

Standard library only, deterministic, no network access.
"""

import os

ENTRY = (
    "Error 409: Thermostat set to 72 by you, "
    "reset to 68 by someone who claims they never touch it."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
