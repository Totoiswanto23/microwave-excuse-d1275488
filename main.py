"""The Microwave's Best Excuse - make.fun bounty entry.

One line, at most 280 characters: the excuse the microwave offers when
the food comes out cold but the plate has been turning the whole time.
The program writes that one line to /output/entry.txt for the judge.
"""

import os
from pathlib import Path

EXCUSE = "I spun the plate for three minutes, lit up, and beeped with total confidence - the food stayed cold, because I only promised rotation, not heat."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
