# Font license audit (2026-12-29, Claude Code)

Catalog: 3,349 families. The site links to each font's ORIGINAL source; it does not host font files.
That is the safest model: we list and link, the source distributes under its own license.

| Source | Families | License | Verdict |
|---|---|---|---|
| Google Fonts | 1,961 | OFL / Apache-2.0 / UFL | OK to list + link; free commercial use. **Fixed 2 bugs (below).** |
| Fontsource (non-Google) | 1,263 | OFL 1,249, MIT 4, Apache 4, Bitstream Vera 4, CC0 1, Unlicense 1 | OK. |
| Fontshare | 65 | ITF Free Font License (64), OFL (1) | Free for personal + commercial use. Linking is fine. Do NOT re-host or bundle the files without re-reading the ITF FFL. |
| Nerd Fonts | 27 | "Mixed" (each patched font keeps its base font's license) | Probably fine (bases are open fonts), but each should show its real base license. TODO. |
| Velvetyne / Omnibus / League / Open Foundry | 33 | OFL | OK. |
| Font Squirrel (via FontGet mirror) | 0 shown (569 left out) | license only "Other" in the mirror | Correctly EXCLUDED. Many Font Squirrel licenses allow commercial use but differ on redistribution/embedding. Add only after a per-font license check. |

## Bugs fixed today (scripts/sources/google_fonts.py)
1. Every Google family was labelled OFL. Real: 44 Apache-2.0 (e.g. Roboto Slab, Chewy, Permanent Marker), 5 UFL (Ubuntu family), rest OFL. Now read from google/fonts folder layout (ofl/, apache/, ufl/).
2. Download/GitHub links used "open-sans" style slugs; Google's folders are "opensans". 1,255 multi-word families linked to 404 pages. Now use the real folder name.
- Remaining: 6 "Edu ..." families whose folder names differ from the family name fall back to ofl/<name>; add a small alias map.

## Rules (keep)
- Only list fonts whose license allows commercial use (policy in discovery/sources-registry.json).
- Link to the source; don't re-host files unless the license clearly allows redistribution (OFL/Apache/MIT/CC0 do; ITF FFL and many Font Squirrel licenses need a read).
- OFL fonts can't be SOLD on their own; free listing is fine.
