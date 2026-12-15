"""Write the make.fun entry text to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = """Excel: count unique items, cleaned and sorted (Microsoft 365)

Formula (paste in D2; messy list in A2:A100):
=LET(vals,TRIM(LOWER(SUBSTITUTE(A2:A100,CHAR(160)," "))),items,UNIQUE(FILTER(vals,vals<>"")),cnt,BYROW(items,LAMBDA(x,SUM(--(vals=x)))),SORTBY(HSTACK(items,cnt),cnt,-1))

Example input A2:A6: Apple | " apple " | Pear | (blank) | Apple
Result spilling from D2 (no header row added):
apple | 3
pear | 1

When to use: a frequency list from a messy column — tags, product names, survey answers — with no pivot table, no helper columns, and no hand-cleaning each spelling variant; it updates itself as rows are added.

Error checklist:
- Stops at row 100: change both A2:A100 to your last row.
- #SPILL!: clear cells below D2 and in column E.
- #NAME?: pre-365 Excel lacks LET/BYROW/HSTACK; use Microsoft 365.
- "Apple." ≠ "Apple": punctuation isn't stripped; remove it first if noise.
- Text numbers stay text; convert with VALUE first if order matters."""


def write_entry(output_dir: Path) -> Path:
    """Validate the entry length, then write it and return its path."""
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(ENTRY)}")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    return target


def main() -> None:
    write_entry(Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
