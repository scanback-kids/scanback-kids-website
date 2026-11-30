# ScanBack Kids V6.15 — DINO-11 approved; DINO-12 pending review

**Review branch:** `review/v615-96-production-integration`. No production branch changes. Paid checkout, commercial printing, real QR issuance and dispatch remain protected.

## DINO-11 — user visual approval
On November 30, 2026, the user explicitly approved the **corrected Blue Ankylosaurus DINO-11 compact V6.15 visual composition** and authorized DINO-12 development using the same styling.

The approved design uses the original authenticated V6.15 blue Ankylosaurus integrated reference `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/11.webp`, SHA-256 `71b51f24712caa66b0521bb3c0da5ff3fd13001f096f5c429cf8c5baad688b6d`. The mismapped newer catalog `assets/print-masters/dino/11.webp` was not used. Digital QA: [GitHub Actions 46453090119](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46453090119), all four text/item cases and sample QR PDF scan passed.

**DINO-11 status:** USER VISUAL APPROVED; DIGITAL QA PASSED; COMMERCIAL PRINT NOT APPROVED; NOT FOR DISPATCH.

## DINO-12 — reference-anchored review
- Original approved V6.15 reference from `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/12.webp`, with configuration title **Orange Crested Dinosaur**, source `cheerful_dinosaur_jungle_name_tag.png`.
- Build script `print-renderer/dino-v615/dino12_reference_compact_v615.py` reads the historical original, verifies identity from design-specific config, preserves the full original upper illustration and adapts it to the 1122×875 compact upper window. It uses the visually approved DINO-11 compact 407px label strip for consistent name, item and QR geometry across the user-approved series.
- DINO-12 exact pixel match to historical full-height composite is not claimed. Artwork geometry is adapted to the approved compact format, and the V6.15 lower strip originates from DINO-11. The new DINO-12 master is **pending user visual approval**.
- Digital proof and dynamic text/QR are **SAMPLE QR ONLY**. Provisional contour needs printer certification.

## Required blockers
Actual allocated QR; separate editable commercial customer labels and QR layers; vendor-approved vector cut geometry and bleed; physical print/substrate/QR scan testing. Do not merge to `main` or enable paid production/dispatch.

## DINO-12 executed proof and findings

- Approved historical `12.webp` SHA-256 is now locked: `187192ccb8d1f9bc2c8098305ad6f8846ae88af7ebc9e5e3d198133b756d39c3`. This is separate from the newer catalog `assets/print-masters/dino/12.webp` and is the actual source used for DINO-12 proof.
- GitHub Actions [run 46454055016](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46454055016) completed rendering and exact source hash validation with sample QR and text QA.
- Four cases MIRA / Water Bottle, KRISHNAANSH / School Water Bottle, ZOE / blank item, AARAV / Water Bottle: name/item fit and sample QR decoding passed; QR independently decoded from final A4 PDF.
- QA 97mm width, proposed 1.5mm external die-cut; one connected alpha component, 124 outline vertices.
- Visually inspected: orange-and-blue crested dinosaur, tail, head, feet retained; V6.15 compact label, yellow item capsule, white QR panel, blue badge, foliage visible. A faint horizontal transition is visible where the rescaled original upper artwork meets the lower label strip; **not** historical exact-match certification. No commercial printer approvals.
- **DINO-12 awaits user visual approval / NOT FOR DISPATCH.**
