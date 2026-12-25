import os
import sys
from pathlib import Path

TEXT = "On the tray, the wrapper crackles; sear a thin 80g beef patty 2 minutes, add American cheese, then close a sesame bun over pickles, onion, ketchup and mustard."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
