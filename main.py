"""Write the fridge's 2 AM complaint to the output directory."""

import os
from pathlib import Path

LINE = (
    "At 2:18 you blamed me for the missing flan, Luis. "
    "My crisper log: 1 flan, eaten 11:40, by you — I kept your receipt at 4°C."
)


def main() -> None:
    # Self-check against the competition cap before writing anything.
    if not 90 <= len(LINE) <= 139:
        raise ValueError(f"line is {len(LINE)} chars, outside 90-139")
    if "\n" in LINE:
        raise ValueError("line must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    entry = out_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    try:
        os.chmod(entry, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
