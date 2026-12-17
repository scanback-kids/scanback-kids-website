# ScanBack Kids V6.15 — DINO-14 visual approval, DINO-15 review

**Branch:** `review/v615-96-production-integration`. No production `main`, checkout, actual QR issuance, commercial print or dispatch changes.

## DINO-14 — visual-approved
The user explicitly approved DINO-14's compact V6.15 Rainbow Stegosaurus composition and authorized DINO-15 on November 30, 2026. This is a **visual approval only**. Original historical V6.15 artwork SHA-256: `092ebd409f93d5bfae7ebca13c0a6bf073e3b7c0479f5cbc37553ed9b7453819`. The approved compact V6.15 output uses the original upper art and DINO-11-derived V6.15 information panel. QA run: [46457430180](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46457430180).

**DINO-14 state:** VISUAL APPROVED / DIGITAL QA PASSED / COMMERCIAL PRINT NOT APPROVED / NOT FOR DISPATCH.

## DINO-15 — review only
- Historical print config: `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/15.json`. Title **Blue Long-Neck Dinosaur**; original artwork filename `cheerful_baby_dinosaur_jungle_sticker.png`; default item `Lunch Box`.
- Historical artwork file: `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/15.webp`. Use this source, NOT an unverified alternate catalog asset.
- Review renderer: `print-renderer/dino-v615/dino15_reference_compact_v615.py`. It proportionally adapts the same 1122×995 historic upper region to 1122×875 (vertical rescale), and reuses the approved DINO-11 407px illustrated lower label strip. The historic full-height exact composite is therefore **not** certified.
- Four text/QR test cases: MIRA/Lunch Box, KRISHNAANSH/School Water Bottle, ZOE/blank item, AARAV/Lunch Box.
- User visual approval: PENDING. Cutter: conceptual and NOT supplier-verified. All QR codes are SAMPLE ONLY.

## Outstanding production gates
Real allocated customer QR, separately editable name/item/QR layers, printer-certified contour and bleed, physical material sample and scan. Commercial printing and dispatch BLOCKED. No deployment or merge to main.

## DINO-15 verification and visual QA

- Historical Blue Long-Neck Dinosaur source `15.webp` verified SHA256 `38821770fb3fdce8dd6e89a1004e2d6077475d26055aa969f9fa9fd55ba51d8e`, then fail-closed checksum pinned in its single-design renderer.
- [GitHub Actions run 46458598058](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46458598058) validates pinned original source, 4 scenario text and QR checks and final A4 PDF sample QR scan.
- DINO-15 output inspected: correct bright blue long-neck dinosaur under jungle leaves, original volcano/waterfalls, 3D feet and tail visible; compact V6.15 approved white/blue nameplate, yellow Lunch Box panel, star badge, white sample QR frame, illustrated footer all visible.
- Visible horizontal scene-to-label transition near y=875, as with prior approved compact designs. NOT historical exact full-height composite.
- Digital width 97 mm, height approximately 110.832 mm; 1 connected external outline, 119 SVG vertices, nominal 1.5 mm offset, not printer-certified.
- **DINO-15 pending user visual approval / SAMPLE QR ONLY / NOT FOR DISPATCH / COMMERCIAL PRINTING BLOCKED**.
