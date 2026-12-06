#!/usr/bin/env python3
"""One emoji for the market today: the slow melt.

Everyone is still smiling in the group chat while the portfolio
quietly liquefies. No crash, no euphoria -- just that sinking,
sliding, pretending-it-is-fine feeling. One glyph says it all.
"""

import os
import sys
from pathlib import Path

# The pick: melting face. Cheerful on top, puddle underneath --
# exactly the market's energy today.
EMOJI = "\U0001FAE0"


def output_directory() -> Path:
    """Where the grader expects the entry, overridable for local runs."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def clear_children(directory: Path) -> None:
    """Empty a directory without removing the directory itself.

    The grader mounts /output as a bind mount, so removing the
    directory would fail; only its children are cleared.
    """
    if not directory.exists():
        directory.mkdir(parents=True, exist_ok=True)
        return
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            for nested in sorted(child.rglob("*"), reverse=True):
                if nested.is_dir() and not nested.is_symlink():
                    nested.rmdir()
                else:
                    nested.unlink()
            child.rmdir()
        else:
            child.unlink()


def validate(text: str) -> str:
    """Guard the gate: exactly one emoji, no words, 1-280 characters."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be empty or only whitespace")
    if len(stripped) != 1:
        raise ValueError("entry must hold exactly one emoji and nothing else")
    if len(text) > 280:
        raise ValueError("entry exceeds the 280 character gate")
    if stripped.isascii():
        raise ValueError("entry must be an emoji, not plain ASCII text")
    return stripped


def main() -> None:
    pick = validate(EMOJI)
    target_dir = output_directory()
    clear_children(target_dir)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(pick + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
