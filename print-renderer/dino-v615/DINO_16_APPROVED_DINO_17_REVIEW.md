# ScanBack Kids V6.15 — DINO-16 visual approval, DINO-17 review

**Protected branch:** `review/v615-96-production-integration`. No production `main` merge, paid checkout, real QR issuance, commercial print or dispatch.

## DINO-16 — user visual approval

The user explicitly approved **DINO-16 Blue Spinosaurus compact V6.15 visual composition** and authorized continuing with DINO-17, retaining the same previously approved compact style. This is a visual approval, **not commercial print approval**.

Historical artwork source: `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/16.webp`, SHA256 `a8e569d66600ac8d8a3820fe5561a7c3180df918cb6b823876d67e460b1ca37d`. GitHub [workflow 46460140412](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46460140412) passed source hash, four name/item examples, sample QR from A4 and provisional cutline validation.

**DINO-16 status: VISUAL APPROVED / DIGITAL QA PASS / COMMERCIAL PRINT APPROVAL PENDING / NOT FOR DISPATCH.**

## DINO-17 — Green Leaf Dinosaur candidate

Historical V6.15 reference config `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/17.json` identifies **Green Leaf Dinosaur**, source `dinosaur_world_personalisation_sticker.png`, default item **Story Book**.

Original integrated source `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/17.webp` must be used, rather than any unverified catalog illustration. Renderer `dino17_reference_compact_v615.py` follows approved compact style: historical upper region 1122×995 scaled to 1122×875, while the authenticated DINO-11 lower 407px illustrated panel supplies dynamically editable name, item and sample QR positioning. This adapted compact view is NOT pixel-identical to full-height historical artwork.

Test cases MIRA/Story Book, KRISHNAANSH/School Water Bottle, ZOE/blank item, AARAV/Story Book. All QR codes SAMPLE ONLY. User visual approval PENDING.

**Production gates:** Production QR, editable production layers, printer-approved die-cut/bleed and physical print/QR testing remain pending. Checkout, commercial printing and dispatch stay blocked.

## DINO-17 executed source-locked QA

- Authenticated historical DINO-17 Green Leaf Dinosaur reference `17.webp` SHA-256: `7cdb1728280ce5a9110084113b5bab04ff5957f6c24773e4b2dfec7ce45eb65d`; locked in `dino17_reference_compact_v615.py` for reproducibility.
- GitHub Actions [run 46462399113](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46462399113) successfully reran the SHA-locked compact renderer, label tests, sample QR and A4 QR tests.
- Four scenarios passed: MIRA/Story Book, KRISHNAANSH/School Water Bottle, ZOE/blank item, AARAV/Story Book. PDF raster QR decode passed.
- Visual inspection of generated full-size proof: green dinosaur with blue spots holding leaves, eggs at base, tail and feet visible, tropical waterfalls; same V6.15 white-blue nameplate, yellow item panel, star badge and white QR panel. The horizontal art-to-label transition is visible at the compact join; the original 1122×995 source top was resized to 1122×875, so historic full composition exact-match is **not** claimed.
- Output 97mm wide × ~110.832mm high, one connected provisional contour, 127 vertices, 1.5mm nominal offset. Printer die-cut not approved.
- **DINO-17 VISUAL APPROVAL PENDING / SAMPLE QR ONLY / COMMERCIAL PRINT AND DISPATCH BLOCKED.**
