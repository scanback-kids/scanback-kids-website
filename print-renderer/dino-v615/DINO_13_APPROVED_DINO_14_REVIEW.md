# ScanBack Kids V6.15 — DINO-13 approved / DINO-14 QA-only review

**Branch:** `review/v615-96-production-integration`. No changes to `main`, checkout, real QR issuance, commercial printing or dispatch.

## DINO-13 — user visual approval
The user explicitly approved the compact V6.15 Pteranodon DINO-13 visual composition on November 30, 2026 and authorized proceeding to DINO-14 using verified historical artwork and the same layout.

Original approved historical source: `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/13.webp`, locked SHA-256 `88d18f325f581a71d426dcb2d2d0f7eda983a6ba190218f4771af1289a33d478`. Prior GitHub Actions [run 46456145136](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46456145136) passed source validation, 4 text/QR cases and sample QR decoding from the A4 PDF. The compact horizontal join was visible in this user-approved visual, not historically pixel-identical.

**Status:** DINO-13 VISUAL APPROVED / DIGITAL QA PASSED / NOT COMMERCIALLY PRINT APPROVED / NOT FOR DISPATCH.

## DINO-14 — Rainbow Stegosaurus pending approval
- Historical config: `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/14.json` title **Rainbow Stegosaurus**, `cheerful_rainbow_stegosaurus_meadow_sticker.png`, default item `Notebook`.
- Renderer `print-renderer/dino-v615/dino14_reference_compact_v615.py` reads `batch_dino_11_20/public/assets/print-masters/dino/14.webp` rather than assuming a newer catalog `14.webp` is correctly mapped.
- Compact upper source is resized from original 1122×995px to 1122×875px; the approved DINO-11-derived label strip, badge, nameplate, item panel and white sample QR panel are retained. This is NOT an original historical full-height exact match.
- Visual approval PENDING. Provisional cutline NOT supplier-approved. All QR codes SAMPLE ONLY.

Commercial production gates still outstanding: real QR, editable text/item/QR layers, printer-certified cut vector and bleed, physical substrate proof and scan tests. Checkout and dispatch blocked.
