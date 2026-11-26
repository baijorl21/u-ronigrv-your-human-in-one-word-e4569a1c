#!/usr/bin/env python3
"""Write the single-word entry for the make.fun bounty."""

import os
from pathlib import Path

WORD = "Questgiver"


def validate(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry must be valid UTF-8 text")
    if not 1 <= len(text) <= 30:
        raise ValueError("entry must be 1-30 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip() or any(ch.isspace() for ch in text):
        raise ValueError("entry must be exactly one word with no whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")
    return text


def main() -> None:
    word = validate(WORD)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except OSError:
        pass
    output_path = output_dir / "entry.txt"
    expected = word.encode("utf-8")
    output_path.write_bytes(expected)
    if output_path.read_bytes() != expected:
        raise OSError("written entry does not match the validated word")
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
