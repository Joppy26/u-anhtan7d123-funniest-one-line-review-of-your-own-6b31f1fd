import os
from pathlib import Path

ENTRY = (
    "Critics call my 2026 a slow-burn comedy: one man, twelve broken "
    "resolutions, and a gym membership that only worked out my auto-debit."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
