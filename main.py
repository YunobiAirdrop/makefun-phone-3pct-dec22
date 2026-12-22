"""Entry: one line spoken by a phone at 3% battery, about to die.

Writes the sentence to /output/entry.txt as the kit requires.
"""

import os

# Final line: the phone spends its last power on revenge, not survival.
# Precise figures (3%, 41 seconds, 2:13am), a named owner addressed
# directly, and a short irreversible consequence to close.
LINE = (
    "Maya, at 3% I'm spending my last 41 seconds sending your ex "
    "the unsent 2:13am draft you swore you'd delete — oops, already sent."
)

LIMIT = 140


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT, f"line is {len(line)} chars, limit {LIMIT}"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
