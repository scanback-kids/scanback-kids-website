# ScanBack Kids V6.15 — DINO-17 visual approval and DINO-18 review

**Branch:** `review/v615-96-production-integration` only. Production `main`, checkout, real QR issuance, commercial printing and dispatch are unchanged.

## DINO-17 — VISUAL APPROVED
On November 30, 2026 the user expressly approved the compact V6.15 composition of **DINO-17 Green Leaf Dinosaur**, and authorized DINO-18 using the same layout. Original historical source `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/17.webp`, SHA-256 `7cdb1728280ce5a9110084113b5bab04ff5957f6c24773e4b2dfec7ce45eb65d`. Digital QA passed in [run 46462399113](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46462399113), including four name/item cases and A4 QR decoding.

Status: **VISUAL APPROVED / DIGITAL QA PASSED / COMMERCIAL PRINT PENDING / NOT FOR DISPATCH**.

## DINO-18 — VISUAL APPROVAL PENDING
Original historical V6.15 config `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/18.json` lists title **Orange T-Rex**, original artwork filename `glossy_chibi_t_rex_jungle_sticker.png`, and default item **Art Kit**. This design must use `batch_dino_11_20/public/assets/print-masters/dino/18.webp`, not an assumed same-index newer catalog asset.

Renderer `dino18_reference_compact_v615.py` uses full historical upper 1122×995 region resized to 1122×875 and the visually approved DINO-11-sourced compact 407px lower information panel containing nameplate, yellow item label, badge, white SAMPLE QR and foliage. This is NOT historical full-height pixel-exact composition.

QA scenarios: MIRA/Art Kit, KRISHNAANSH/School Water Bottle, ZOE/blank item, AARAV/Art Kit. Source SHA and output tests to be recorded following run.

Production requirements still unresolved: real allocated QR, fully editable production name/item/QR layers, printer-certified die-cut and bleed, physical printing and scan validation. **Commercial print and dispatch blocked.**
