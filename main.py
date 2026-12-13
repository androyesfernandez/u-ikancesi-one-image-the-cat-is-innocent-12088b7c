"""Emit the bundled cat image to /output/entry.png, byte for byte."""

import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "cat.jpg"
    if not source.is_file():
        raise FileNotFoundError(f"bundled image missing: {source}")
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    if target.stat().st_size != source.stat().st_size:
        raise OSError(f"copy truncated: {target} differs in size from {source}")


if __name__ == "__main__":
    main()
