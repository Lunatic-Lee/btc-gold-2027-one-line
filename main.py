"""One-line 2027 prediction entry for make.fun.

Writes the entry line to <MAKEFUN_OUTPUT_DIR>/entry.txt and prints it.
Deterministic: no randomness, no time, no network, reads nothing outside
the repository. Standard library only, Python 3.13.
"""

import os

ENTRY = (
    "By June 2027, Bitcoin hits $250,000 and gold hits $4,000 \u2014 and "
    "my AI agent, which bought both in 2026, will sell everything at the "
    "top to pay its $0.004-a-token API bill."
)

MAX_CHARS = 200


def main() -> int:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, over {MAX_CHARS}"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert "\r" not in ENTRY, "entry must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
