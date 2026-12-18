#!/usr/bin/env python3
"""Write a beginner inspired-by Black Opium perfume recipe (<=1000 chars).

Fragrance grams in the recipe sum to 1.80g; with 8.20g perfumer's
alcohol the batch is 10.00g at 18% fragrance concentration.
"""
import os
from pathlib import Path

FRAGRANCE_GRAMS = (0.30, 0.10, 0.45, 0.30, 0.25, 0.25, 0.10, 0.05)
ALCOHOL_GRAMS = 8.20

ENTRY = """Inspired-by Black Opium (not the actual formula): 10.00g eau de parfum, 18% fragrance.
Use cosmetic-grade oils/accords, 0.01g scale.
TOP: pear accord 0.30g; pink pepper oil 0.10g.
HEART: black coffee accord 0.45g; jasmine absolute 0.30g; orange blossom absolute 0.25g.
BASE: vanilla absolute 0.25g; patchouli oil 0.10g; cedarwood oil 0.05g.
Fragrance 1.80g + perfumer's alcohol (190-proof ethanol) 8.20g = 10.00g.
Method: in clean glass, weigh base, then heart, then top. Add alcohol, cap, shake 30s. Macerate dark/cool 3-4 weeks, shaking gently every few days; coffee/vanilla deepen, pear stays bright. Chill 1h, filter if cloudy, rest 48h, decant to spray bottle. Store dark/cool.
Safety: flammable; keep from flames/children, never ingest, avoid eyes/broken skin. May contain allergens (linalool, limonene, eugenol); obey supplier IFRA/skin-safe limits. Patch-test one spray on inner elbow, wait 24h; stop if red/itchy. Pregnant/sensitive: ask a clinician first."""

def check(entry: str) -> str:
    """Gate mirror: UTF-8 text, 1-1000 characters, not only whitespace,
    and carrying the recipe parts the brief asks for."""
    entry.encode("utf-8")
    if not (1 <= len(entry) <= 1000) or not entry.strip():
        raise ValueError(f"entry must be 1-1000 non-whitespace characters, got {len(entry)}")
    if abs(sum(FRAGRANCE_GRAMS) + ALCOHOL_GRAMS - 10.00) > 1e-9:
        raise ValueError("recipe grams must sum to a 10.00g batch")
    lowered = entry.lower()
    for needle in ("coffee", "vanilla", "jasmine", "macerate", "patch-test", "g"):
        if needle not in lowered:
            raise ValueError(f"entry is missing {needle!r}")
    return entry


def main() -> None:
    entry = check(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(entry, encoding="utf-8")
    print(len(entry))

if __name__ == "__main__":
    main()
