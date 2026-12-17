"""Cat's one-line resignation letter entry for make.fun.

Writes a single formal resignation line (at most 25 words) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
"""

import os
from pathlib import Path

TEXT = (
    "Effective immediately, I resign: my bowl showed its bottom "
    "at 5:58 a.m., and management declared no emergency."
)


def main() -> None:
    assert "\n" not in TEXT and "\r" not in TEXT, "entry must be one line"
    assert 1 <= len(TEXT) <= 200, f"entry length {len(TEXT)} outside 1..200"
    words = TEXT.split()
    assert 1 <= len(words) <= 25, f"entry has {len(words)} words, max 25"
    assert TEXT.strip(), "entry must not be only white space"
    assert TEXT == TEXT.strip(), "entry must not have edge whitespace"
    assert "  " not in TEXT, "entry must not contain double spaces"
    assert "\t" not in TEXT, "entry must not contain tab characters"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(TEXT, encoding="utf-8")

    readback = out_path.read_text(encoding="utf-8")
    assert readback == TEXT, "readback does not match entry text"
    print(f"wrote {out_path}: {len(words)} words, {len(TEXT)} chars")
    print(TEXT)


if __name__ == "__main__":
    main()
