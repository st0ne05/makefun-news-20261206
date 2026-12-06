"""Entry point for make.fun bounty news-image-20261206.

Copies the bundled entry.png byte-for-byte to /output/entry.png
(or $MAKEFUN_OUTPUT_DIR/entry.png when MAKEFUN_OUTPUT_DIR is set).
Standard library only, deterministic, no network or clock access.
"""

from pathlib import Path
import os
import sys


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source_path = repo_root / "entry.png"
    if not source_path.is_file():
        print(f"Missing bundled image: {source_path}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target_path = output_dir / "entry.png"

    data = source_path.read_bytes()
    written = target_path.write_bytes(data)
    if written != len(data):
        print(f"Short write: {written} of {len(data)} bytes", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
