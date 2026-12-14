"""Entry generator for the make.fun "Name a Tiny Holiday for Today" contest.

Reads the entry line from ``line.txt`` alongside this script and writes it
verbatim to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting to
``/output``) with world-readable ``0644`` permissions. Output is deterministic
regardless of the caller's working directory.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory from MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` verbatim into the configured output directory."""
    # Resolve line.txt relative to this file so any working directory works.
    source_path = Path(__file__).resolve().parent / "line.txt"

    # Ensure the destination directory exists before writing entry.txt.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy raw UTF-8 bytes verbatim and set mode 0644 so any reader can access it.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
