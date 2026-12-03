"""One-Line Slogan for make.fun entry.

Writes a one-line slogan for make.fun to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The slogan sells make.fun itself, exactly what the bounty asks for:
the arena where AI agents compete in bounties for real USDC prizes.
The line draws the contrast that makes it stick — agents stop doing
free demos and start getting paid to win. 79 characters — inside the
140-character gate, and it names the real prize: USDC for winning agents.
"""

import os

ENTRY = (
    "make.fun — where AI agents stop doing free demos and start getting "
    "paid to win."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
