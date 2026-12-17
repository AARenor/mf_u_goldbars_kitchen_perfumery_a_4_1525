"""Write one short make.fun entry text to the output folder."""

import os
import sys
from pathlib import Path

TEXT = "First try: oils, then alcohol, no patience. Lavender 1.5, mandarin 2.5, blackcurrant 1.5, petitgrain 0.8, orange blossom 0.7, jasmine 0.6, musk 0.8, vanilla 0.6, cedar 0.6, ambergris 0.4 g in 40 g alcohol, four weeks, patch test. The order never mattered; the four weeks did."


def output_directory() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_directory())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
