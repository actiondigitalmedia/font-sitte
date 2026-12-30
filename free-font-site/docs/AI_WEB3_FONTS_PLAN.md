# Plan: our own AI-designed "Web 3.0" fonts (2026-12-29)

Goal: an "Originals" collection on the font site: futuristic / crypto / holographic / glitch display fonts,
released free under the SIL Open Font License, which also gives the site something no aggregator has.

## Pipeline
1. **Brief per font**: style (geometric neon, pixel/voxel, liquid chrome, glitch, monoline tech), character set
   (A–Z, a–z, 0–9, punctuation, $ € ₿ Ξ), weights.
2. **Glyph design** (two routes):
   - Geometric/pixel/monoline styles: a strong coding model writes the SVG paths for each glyph directly
     from a construction grid (clean vectors, consistent stems).
   - Organic/liquid/3D-looking styles: an image model (ComfyUI/RunPod setup we already have) generates
     glyph sheets on a fixed grid → vectorize with potrace.
3. **Build** with fontmake or FontForge's Python API: outlines → .ufo → OTF/TTF/WOFF2; set spacing,
   basic kerning, metadata, OFL license text.
4. **Test**: render specimen pages, check every glyph, check in browsers + Word/Canva.
5. **Publish**: our own GitHub repo per font (OFL), listed on the font site as source "originals".
6. **Variable font later**: an axis like "glow"/"weight" for animated web headers.

## Notes
- Copyright of purely AI-generated designs is uncertain (US Copyright Office has refused protection for
  output with no human authorship). Plan for human editing of each font and release under OFL anyway:
  the point is free use + traffic, not protection.
- Don't train on or imitate specific commercial fonts; describe styles, not other fonts by name.
- First milestone: one geometric display font, uppercase + numbers + crypto symbols, built end to end.
