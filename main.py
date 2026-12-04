#!/usr/bin/env python3
"""The Headline From Crypto's Last Day -- make.fun entry.

Writes one newspaper headline (a single line) to /output/entry.txt.
Standard library only; no network access; fully deterministic.
"""

import os

HEADLINE = "Bitcoin Dies at $0; Experts Call It a Buying Opportunity"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
