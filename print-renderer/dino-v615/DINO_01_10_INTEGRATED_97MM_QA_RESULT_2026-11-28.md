# Dinosaur 01–10 integrated 97 mm QA result — 2026-11-28

**Status: development proof generated, visually corrected, final print approval blocked.**

Review branch only: `review/v615-96-production-integration`.
Renderer: `print-renderer/dino-v615/build_integrated_97mm_qa.py`.
Final workflow run: [46173852816](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46173852816).
Artifact: `DINO_01_10_97mm_integrated_QA_NOT_APPROVED`.

## Executed

- 10 catalog illustrations loaded at source resolution **1448×1086**, SHA-256 verified against the locked register before use.
- User-approved visual mapping preserved: DINO-01 green T-Rex and DINO-02 purple Triceratops; all other DINO-03–10 catalog illustrations kept in their existing numbered slots.
- Generated **10 integrated QA sticker composites**, each **97 mm wide** and **101 mm high**, with separate programmatically adjustable child-name and item-name positions and 17.5 mm QR image panel.
- Generated **three portrait A4 proof pages** with 2×2, 2×2 and 2×1 layouts; visual previews and JSON QA report uploaded as GitHub Actions artifact.
- First-run A4 review found the fixed header touched the illustrated scene/nameplate. This was corrected in renderer commit `397418494e686f6be4229b54a0098412581fdfdc`; all three revised pages visually inspected.
- QA report checks: **10/10 catalog SHA-256**, **10/10 source QR digital scans**, short-name/blank-item and long-name/long-item programmatic text bounding tests passed.
- Additional independent PDF verification: rasterized the actual final A4 PDF at **300 DPI**, cropped all ten QR regions, and decoded with OpenCV QRCodeDetector: **10/10 passed** against synthetic demonstration HTTPS destinations.

## Why final print-master signoff remains blocked

1. **The integrated panel and outline are newly reconstructed QA styling, not a verified pixel-identical recovery of the original V6.15 historical composites.** Approved source art identities are preserved, but the old full sticker compositions were not matched exactly.
2. **Outer contour is a provisional raster silhouette**, not a verified machine-cut vector path; bleed and cutter tolerances are not certified.
3. QR destinations are **synthetic demonstration links**, not customer-bound Supabase items. Production allocation and end-to-end finder notification are untested in this proof.
4. Generated A4 PDF currently embeds rasterized dynamic text and QR in each image. They remain programmatically configurable in the renderer but are **not yet editable as independently selectable PDF vector text/QR layers**; that upgrade is required for the commercial print pipeline.
5. Physical print/adhesion/scan checks and supplier-specific sizing remain pending.

**Disposition:** all ten are `QA_GENERATED_NEEDS_ORIGINAL_V615_COMPOSITION_AND_CUTLINE_VERIFICATION`; none are approved for commercial printing, dispatch, payment or launch. The live site and production registry were not modified.

## Next engineering gate

Implement true PDF vector text and QR layers, a source-backed contour path, visual matching against individually approved original composite references, and rigorous 97 mm cut/bleed tests. Do not silently certify these proof candidates as final V6.15 masters.
