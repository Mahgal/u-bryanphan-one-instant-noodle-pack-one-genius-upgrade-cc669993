"""Instant Noodle Upgrade entry: one sentence, at most 180 characters."""

import sys
from pathlib import Path

# One upgrade only, so the sentence commits: chili crisp, bloomed in
# its own hot oil at the end. It is cheap, keeps in the cupboard, and
# changes gloss, aroma and heat in a single spoonful.
LINE = (
    "Finish the bowl with a spoonful of chili crisp bloomed in its own "
    "hot oil, so every strand turns glossy, smoky and tingling with heat."
)

LIMIT = 180


def check(line: str) -> None:
    if len(line) > LIMIT:
        raise ValueError(f"the line runs {len(line)} characters, over {LIMIT}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("the upgrade must be a single sentence")
    if "chili crisp" not in line:
        raise ValueError("the sentence must name its one upgrade")
    if " and a " in line:
        raise ValueError("one upgrade only; a second addition dilutes it")


def main() -> int:
    check(LINE)
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
