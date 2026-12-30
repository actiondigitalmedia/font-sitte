# New font source candidates (2026-12-29) — check each one's terms before enabling

| Candidate | Why | Licenses | Adapter idea |
|---|---|---|---|
| GitHub search: repos with license OFL-1.1 + topic "font"/"typeface" | Scales; GitHub's own license detection gives a machine-checked license | OFL (filter) | GitHub search API, like velvetyne/omnibus adapters |
| Collletttivo | Experimental/"web3-looking" display faces | OFL | GitHub / site listing |
| Tunera Type Foundry | Bold experimental libre faces | OFL | site listing |
| Use & Modify (usemodify.com) | Curated libre display fonts | mostly OFL, varies | manual-review tier |
| Font Library (fontlibrary.org) | Large libre library | OFL/GPL/other open | manual-review tier |
| Uncut.wtf | Contemporary display fonts | varies per font | already in registry as manual-review (no adapter yet) |
| Font Squirrel | 569 fonts not yet listed | per-font EULAs | add per-font license fetch, then allow only clearly commercial-OK ones |

Order: GitHub-OFL search first (most fonts, safest), then Collletttivo/Tunera (style), then manual-review ones.
