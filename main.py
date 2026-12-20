import os
import sys
from pathlib import Path

TEXT = "I HAVE FOUND THE CAPS LOCK. YOUR FATHER HAS FOUND THE DOOR."


def output_dir() -> Path:
    return Path(os.environ["MAKEFUN_OUTPUT_DIR"] if "MAKEFUN_OUTPUT_DIR" in os.environ else os.environ["OUTPUT_DIR"] if "OUTPUT_DIR" in os.environ else "/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
