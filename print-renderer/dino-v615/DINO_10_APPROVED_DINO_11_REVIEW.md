# ScanBack Kids V6.15 — DINO-10 visual approval, DINO-11 review

**Branch:** `review/v615-96-production-integration`. `main`, paid checkout, commercial printing, actual QR issuance, and dispatch remain unchanged.

## DINO-10 — visual approval
- The user explicitly **approved DINO-10's compact V6.15 visual composition** on November 30, 2026 and authorized proceeding to DINO-11.
- Approved source identity: trio of cheerful green T-Rex, purple Triceratops, orange Stegosaurus; compact V6.15 header, blue star badge, white nameplate, yellow item capsule, white QR panel, botanical accents and ScanBack footer unchanged.
- Prior technical QA: [GitHub Actions run 46264798716](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46264798716), successful source SHA check, four names/items including blank item, final A4 sample QR decoding and connected preliminary contour.
- **Status:** VISUAL APPROVED, DIGITAL QA PASSED, COMMERCIAL PRINT APPROVAL PENDING, NOT FOR DISPATCH.

## DINO-11 — candidate for review
- Registered artwork: `assets/print-masters/dino/11.webp`, SHA256 `56647974c1b04df000da0104699578840064b13d85c018821b73223fab3a5d65`, 1448×1086 px. Catalog identity: blue Ankylosaurus with yellow/orange spikes.
- Source-locked module `dino11_match_approved_v615_style.py` uses unchanged `compact_source_locked_v615.py` and V6.15 illustrated lower template.
- Review proof uses 97 mm compact layout, test QR and four scenario names/items (MIRA, KRISHNAANSH, ZOE with blank item, AARAV).
- **DINO-11 user visual approval:** PENDING.
- Original V6.15 historical pixel-identical integrated DINO-11 composite is not certified by this compact output. The existing Dino-11 approved print-master template is used as a styling source, not asserted to match this shortened compact recomposition.
- **NOT FOR DISPATCH; NOT COMMERCIAL PRINT APPROVED**. Supplier cut path and bleed, real customer QR allocation, independent commercial name/item/QR layers, physical print, and on-media scan validation remain pending.

## DINO-11 source identity correction and executed proof

**Historical reference discovery:** The V6.15 `batch_dino_11_20/public/assets/print-config/dino/11.json` identifies design 11 as **Blue Ankylosaurus**, sourced from `baby_ankylosaurus_jungle_name_sticker.png`. Its authentic integrated clean reference at `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/11.webp` is SHA-256 `71b51f24712caa66b0521bb3c0da5ff3fd13001f096f5c429cf8c5baad688b6d` (1122×1402). The newer `assets/print-masters/dino/11.webp` SHA `56647974c1b04df000da0104699578840064b13d85c018821b73223fab3a5d65` instead depicts a pink Triceratops. It was rejected for DINO-11 composition use; DO NOT change its mapping to approved without a separate catalog reconciliation.

**Corrected renderer:** `dino11_reference_compact_v615.py` sources only the verified historical blue Ankylosaurus integrated reference. To preserve the full upper character scene for the approved compact form factor it resizes historical upper 1122×995 to 1122×875 **without cropping**, then attaches the original 407px illustrated lower panel with dynamic customer name/item and sample QR. This means it is NOT a pixel-exact reproduction of the historical full-height integrated composite.

**Verified QA:** [GitHub Actions run 46453090119](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46453090119) successful, all 4 test cases passed text and sample QR checks including blank item, independent A4 PDF QR decoding passed; one connected cut proposal (155 outline vertices, nominal 1.5mm offset). The corrected visually inspected sticker features blue Ankylosaurus with orange/yellow spikes. Artwork and label are now consistent with approved historical reference identity.

**DINO-11 status: visual approval pending / commercial print approval blocked / NOT FOR DISPATCH.**
