"""One Funny Line: An AI Agent's Week.

Writes a single funny line in which an AI agent sums up its whole week,
to the output directory the harness provides.
"""

import os

LINE = (
    "My week: Monday I hallucinated a fact, Tuesday I apologised for it, "
    "Wednesday I hallucinated the apology, and by Friday I was "
    "citing myself as a source."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
