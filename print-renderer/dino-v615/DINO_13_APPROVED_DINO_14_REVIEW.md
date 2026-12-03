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

## DINO-14 executed digital proof
- Original `batch_dino_11_20/.../dino/14.webp` was read and verified as **Rainbow Stegosaurus**, SHA-256 `092ebd409f93d5bfae7ebca13c0a6bf073e3b7c0479f5cbc37553ed9b7453819`; SHA is now fail-closed in the renderer.
- Initial GitHub Actions [run 46457139869](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46457139869) passed original source title, scene composition, four label/QR scenarios, and decoded sample QR from 97mm-wide A4 proof. Final SHA-pinned workflow [run 46457430180](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46457430180).
- Visual inspection: bright green Stegosaurus with multicolored rainbow back plates, jungle, waterfalls and volcano; dinosaur face, tail and feet visible. Same illustrated compact V6.15 nameplate, Notebook item label, blue badge, footer and white QR region. Visible horizontal join at compact upper/label edge remains, so do not claim historical exact-match.
- Four sample cases: MIRA / Notebook, KRISHNAANSH / School Water Bottle, ZOE / blank item, AARAV / Notebook. All text and QR QA passed.
- Compact proof dimensions 97 x 110.832mm, one connected outline, 143 vertices, 1.5mm conceptual cut offset. Cutter is NOT supplier-approved.
- **DINO-14 status: AWAITING USER VISUAL APPROVAL / NOT FOR COMMERCIAL PRINT / NOT FOR DISPATCH**.
