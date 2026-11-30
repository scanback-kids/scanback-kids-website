# ScanBack Kids V6.15 — DINO-12 approved; DINO-13 pending visual review

**Protected branch:** `review/v615-96-production-integration`. No changes to production checkout, paid orders, QR issuance or dispatch.

## DINO-12 — USER VISUAL APPROVED
The user explicitly approved the compact V6.15 **Orange Crested Dinosaur DINO-12** visual composition on November 30, 2026 and authorized the next single-design DINO-13 review using historical verified artwork and the same layout.

The approved visual source is historical V6.15 `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/12.webp`, locked SHA256 `187192ccb8d1f9bc2c8098305ad6f8846ae88af7ebc9e5e3d198133b756d39c3`; compact proof uses previously approved V6.15 illustrated lower label strip. Technical proof [workflow 46454055016](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46454055016) passed source check, dynamic text cases, blank item and sample QR from A4 PDF. A slight transition at the illustration-to-label join was visible in the approved visual, not certified exact-match to the historical full-height artwork.

**Status:** DINO-12 VISUAL APPROVED / DIGITAL QA PASSED / PRINTER APPROVAL PENDING / NOT FOR DISPATCH.

## DINO-13 — Pteranodon (candidate)
- Original historical V6.15 configuration `public/assets/print-config/dino/13.json` identifies **Pteranodon**, source `cheerful_pteranodon_paradise_sticker.png`, default item `Pencil Box`.
- Approved-family original source to verify: `public/assets/print-masters/dino/13.webp` from `batch_dino_11_20`, rather than assume the current catalog art binary is correctly mapped.
- Compact rendering uses existing prior-approved DINO-11 407px nameplate, yellow item capsule, blue star badge and white QR panel with the historical Pteranodon upper scene; no commercial QR issuance.
- Human visual approval pending. Original historical exact integrated-composite equivalence is not claimed due to geometry adaptation.

## Outstanding commercial blockers (all dinosaurs)
Actual allocated customer QR, printer-certified cut vector/bleed and substrate tests, individual editable text/item/QR print layers, proof from physical print and scan. Commercial printing, checkout, and dispatch remain disabled.

## DINO-13 digital proof evidence and review caveat
- Historical V6.15 Pteranodon integrated master `13.webp` verified SHA-256 `88d18f325f581a71d426dcb2d2d0f7eda983a6ba190218f4771af1289a33d478`. This checksum is now locked in the renderer; a wrong DINO-12 source path was detected in the first trial and corrected before proof completion.
- [GitHub Actions 46456145136](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46456145136) completed proof rendering and checks with locked source.
- Pteranodon (orange-and-blue flying dinosaur), orange wings and beak, waterfalls and jungle are visible in source-locked upper artwork. Same approved compact V6.15 nameplate, blue star badge, yellow item area, white sample QR panel and foliage used. The source upper scene is compressed from 1122×995 to 1122×875, not cropped.
- Four name/item cases passed, including KRISHNAANSH long-name and ZOE blank item. All sticker sample QR scans passed; sample QR also decoded from actual A4 PDF.
- A4 proof width 97mm, compact height 110.832mm. One connected proposed cutline with 151 vertices, nominal 1.5mm cutter offset, not certified.
- **Visual QA limitation:** Noticeable horizontal join at y≈875px, where original Pteranodon upper scene meets reused DINO-11 lower label strip. This is a reconstruction of approved compact direction and NOT historical pixel-exact DINO-13 integration.
- **Status: DINO-13 AWAITING USER VISUAL APPROVAL / NOT FOR DISPATCH.** Printer and commercial QR validations remain blocked.
