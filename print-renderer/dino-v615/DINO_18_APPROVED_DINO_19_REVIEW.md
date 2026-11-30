# ScanBack Kids V6.15 — DINO-18 visual approved; DINO-19 for review

Branch `review/v615-96-production-integration` only; commercial printing, checkout and dispatch stay blocked.

## DINO-18 — approved visual composition
User approved the **DINO-18 Orange T-Rex compact V6.15 visual composition** and requested DINO-19 with verified original artwork and unchanged compact layout. This is **not** final commercial printing approval. Original historical master SHA256 `c9dbff1dd2e53c5b531b90c74eec5b3641cbe320ec01e31251a55a47d834f759`; previous successful [digital QA 46465447903](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46465447903).

DINO-18: **VISUAL APPROVED / DIGITAL QA PASS / SAMPLE QR ONLY / NOT FOR DISPATCH**.

## DINO-19 — Orange Pachycephalosaurus visual candidate
Historical config `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/19.json` identifies **Orange Pachycephalosaurus**, source `dinosaur_jungle_adventure_sticker_label.png`, default item **Jacket**. Its historical print master is `.../public/assets/print-masters/dino/19.webp`, never a substituted unverified catalog asset.

The `dino19_reference_compact_v615.py` renderer keeps the approved compact V6.15 label panel from the authenticated DINO-11 historical master and proportionally adapts the historical DINO-19 upper 1122x995px image to 1122x875px. The same illustrated nameplate, yellow item capsule, star badge, QR white region, footer and lower foliage remain in place. This is *not* a pixel-exact historical full-height master.

Cases: MIRA/Jacket, KRISHNAANSH/School Water Bottle, ZOE/blank item, AARAV/Jacket; SAMPLE QR ONLY. DINO-19 visual approval **PENDING**.

## Safety / production gates
Real customer QR, separated editable name/item/QR print layers, certified die-cut and bleed, substrate and physical scannability remain outstanding. No merge to `main`; no paid checkout, printing or dispatch activation.

## DINO-19 actual source and QA results
- Historical original `dino/19.webp` fingerprint **SHA256 `0475f4d0ce7a3126e0ff17f006b969305b892f351b514554f2013a2a97905a61`**, pinned fail-closed in the renderer.
- GitHub [final workflow run 46467316095](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46467316095) succeeded after checksum lock. Four name/item tests (MIRA, KRISHNAANSH, ZOE blank, AARAV) passed, sample QRs decoded, and QR scan from the actual A4 proof passed.
- Full-size visual QA: bright orange spotted Pachycephalosaurus with a tan cranial dome, feet and tail visible. Compact V6.15 blue-bordered nameplate, yellow Jacket capsule, star badge, sample QR panel, illustrated foliage and footer visible. Horizontal join through foliage just above the header is visible, as with the approved compact construction.
- Physical proof width **97 mm**, height ≈110.83 mm, proposed 1.5 mm cut offset. The alpha analysis reports **7 separate connected components**, although the exported SVG extracts the largest outer contour only. This is **NOT certified as a one-piece commercial cutter geometry** and must be reconciled before printer approval.
- Historic 1122×1402 master is adapted to 1122×1282, not pixel-exact. Commercial real QR, editable layers, die-cut validation and physical printed scan are all pending.
- **DINO-19: VISUAL APPROVAL PENDING / DIGITAL TEXT AND QR QA PASSED / COMMERCIAL PRINT AND DISPATCH BLOCKED.**
