"""One-line entry: a cat called Kevin, and the reason why.

The brief asks for a cat's name plus the true story behind it, in a single
line. This module carries that line and publishes it as the entry output."""

from os import environ
from pathlib import Path
import sys

CAT_LINE = "Kevin, because he looks like a Kevin — permanently disappointed in everything, especially me."
FALLBACK_OUTPUT = Path("/output/entry.txt")
CHARACTER_CEILING = 280


def pick_output_path() -> Path:
    """Return where the line goes: argv first, then $OUTPUT_PATH, then default."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    override = environ.get("OUTPUT_PATH", "")
    return Path(override) if override else FALLBACK_OUTPUT


def sanity_check(line: str) -> str:
    """Validate the line and hand it back: one line, plain text, within limit."""
    if not line:
        raise ValueError("the entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must fit on one line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("the entry must not carry control characters")
    if len(line) > CHARACTER_CEILING:
        raise ValueError("the entry is over the 280-character limit")
    return line


def publish(line: str, target: Path) -> None:
    """Write the line verbatim: no trailing newline, readable by everyone."""
    line = sanity_check(line)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    target.chmod(0o644)
    if target.read_text(encoding="utf-8") != line:
        raise IOError("the written entry does not match the line")


def main() -> int:
    publish(CAT_LINE, pick_output_path())
    return 0


if __name__ == "__main__":  # script entry
    sys.exit(main())
