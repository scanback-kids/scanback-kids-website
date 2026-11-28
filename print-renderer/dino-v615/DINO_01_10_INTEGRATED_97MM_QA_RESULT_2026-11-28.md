# Dinosaur 01–10 integrated 97 mm QA result — 2026-11-28

**Status: development proof generated, visually corrected, final print approval blocked.**

Review branch only: `review/v615-96-production-integration`.
Renderer: `print-renderer/dino-v615/build_integrated_97mm_qa.py`.
Final vector-proof workflow run: [46174108379](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46174108379).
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
4. **RESOLVED for QA (commit c939af7):** A4 PDF now places the child-name, item-name, ownership header and QR modules as separate selectable vector objects over the preserved raster illustration/panel background. PDF text extraction succeeded, and all **10/10 QR codes decoded again from the final vector PDF rasterized at 300 DPI**. Customer/order integration remains pending.
5. Physical print/adhesion/scan checks and supplier-specific sizing remain pending.

**Disposition:** all ten are `QA_GENERATED_NEEDS_ORIGINAL_V615_COMPOSITION_AND_CUTLINE_VERIFICATION`; none are approved for commercial printing, dispatch, payment or launch. The live site and production registry were not modified.

## Next engineering gate

Implement true PDF vector text and QR layers, a source-backed contour path, visual matching against individually approved original composite references, and rigorous 97 mm cut/bleed tests. Do not silently certify these proof candidates as final V6.15 masters.

## Final vector-layer QA revision

- Commit: `c939af7ec52fd5a95b828248cb768ee493f0c590`.
- GitHub Actions run: `46174108379` — succeeded.
- All three pages visually re-inspected: no header-to-nameplate collision, no visible text touching name/item plate borders, QR positioned inside white scanning panel.
- Real 300-DPI PDF QR scan independently verified 10/10; destinations remain **SAMPLE QR ONLY**.
- The final source-locked reconstructed style is **not** identical to all historical V6.15 composites and the cut contour remains provisional; continue blocking commercial approval.
