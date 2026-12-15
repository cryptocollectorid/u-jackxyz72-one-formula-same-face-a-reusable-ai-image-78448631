#!/usr/bin/env python3
"""Write the make.fun entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)."""
import os
import sys
from pathlib import Path

ENTRY = """ONE FORMULA, SAME FACE: NARA VOSS
FACE (never edit): 32, olive skin, mole below left eye, scar in right brow tail, left eye amber/right hazel, black centre-parted chin bob, left-nostril ring.
STYLE (verbatim): photoreal portrait, 85mm f/2.0, soft left window light, teal-amber palette, grain.
NEGATIVE: no face/age/hair change, extra mole/scar, eye swap, cartoon, plastic skin.
TEMPLATE: [FACE]+[STYLE]+{scene},{wardrobe},{action},{expression}+[NEGATIVE]; slots only change.
1) rainy cafe, rust trench, chipped mug in hand, tired half-smile [85mm f/2.0, left window light, teal-amber]
2) dawn greenhouse, cream linen, watering orchids, looking away [85mm f/2.0, left window light, teal-amber]
3) night train, charcoal blazer, reading map, faint grin [85mm f/2.0, left window light, teal-amber]
CHECK (fail: regenerate, fix 1 slot): likeness—mole/scar/amber-hazel/parting, right sides? light—soft, from left, no flip? palette—teal/amber only, no neon creep? skin—real texture, grain kept?"""


def main() -> int:
    if not 1 <= len(ENTRY) <= 1000:
        print(f"entry length {len(ENTRY)} outside gate 1-1000", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
