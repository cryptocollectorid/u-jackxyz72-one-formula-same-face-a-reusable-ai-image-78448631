#!/usr/bin/env python3
"""Write the make.fun entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)."""
import os
import sys
from pathlib import Path

ENTRY = """ONE FORMULA, SAME FACE: NARA VOSS
FACE (never edit): 32, olive skin, mole below left eye, scar in right brow tail, left eye amber/right hazel, black centre-parted chin bob, left-nostril ring.
STYLE (verbatim): photoreal, 85mm f/2.0, soft left window light, teal-amber palette, grain.
NEGATIVE: no face/age/hair change, extra mole/scar, eye swap, cartoon, plastic skin.
TEMPLATE: [FACE]+[STYLE]+{scene},{wardrobe},{action},{expression}+[NEGATIVE]; only slots change; reuse seed/ref.
1) rainy cafe, rust trench, chipped mug in hand, tired half-smile [85mm f/2.0, left window light, teal-amber]
2) dawn greenhouse, cream linen, watering orchids, looking away [85mm f/2.0, left window light, teal-amber]
3) night train, charcoal blazer, reading map, faint grin [85mm f/2.0, left window light, teal-amber]
CHECK (fail=regen, fix 1 slot): likeness—mole/scar/amber-hazel/parting, right sides? light—soft, from left, no flip? palette—teal/amber only, no neon creep? skin—real texture, grain kept?"""

# Anchors that must survive any future edit: identity, style lock, the four
# fill-in slots, all three worked scenes, and the drift checklist.
REQUIRED = (
    "FACE (never edit):",
    "mole below left eye",
    "scar in right brow tail",
    "left eye amber/right hazel",
    "STYLE (verbatim):",
    "85mm f/2.0",
    "NEGATIVE:",
    "TEMPLATE:",
    "{scene}",
    "{wardrobe}",
    "{action}",
    "{expression}",
    "\n1)",
    "\n2)",
    "\n3)",
    "CHECK",
)


def validate(entry: str) -> list[str]:
    """Return every gate/anchor problem with *entry* (empty list = pass)."""
    errors: list[str] = []
    if not 1 <= len(entry) <= 1000:
        errors.append(f"entry length {len(entry)} outside gate 1-1000")
    missing = [marker for marker in REQUIRED if marker not in entry]
    if missing:
        errors.append(f"missing required anchor(s): {', '.join(missing)!r}")
    if entry != entry.strip():
        errors.append("entry has leading/trailing whitespace")
    if "  " in entry:
        errors.append("entry contains a double space (wasted characters)")
    return errors


def main() -> int:
    errors = validate(ENTRY)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
