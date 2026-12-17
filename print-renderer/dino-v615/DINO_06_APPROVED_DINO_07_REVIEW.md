# ScanBack Kids V6.15 — DINO-06 approval and DINO-07 development

**Protected branch:** `review/v615-96-production-integration`. Do not merge to `main`; checkout, commercial print and dispatch are unchanged.

## DINO-06 — visual approval recorded
The user **approved DINO-06's compact V6.15 visual composition** and authorized proceeding to DINO-07 using that same layout. This is **visual-only approval**, not commercial print approval or historical exact-match certification. DINO-06 is the approved blue spiked dinosaur.

Technical QA evidence: GitHub Actions [46261949070](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46261949070) completed successfully with source checksum, four name/item scenarios, blank item, one connected contour and a sample QR decoded from the final A4 PDF.

**DINO-06 status:** VISUAL APPROVED / DIGITAL QA PASS / SAMPLE QR ONLY / PRINT APPROVAL PENDING / NOT FOR DISPATCH.

## DINO-07 — new review candidate
- Approved standalone artwork identity: **pink long-neck dinosaur with eggs** (per DINO-07 catalog illustration).
- Source: `assets/print-masters/dino/07.webp`, SHA-256 `3e7701368a1804a6640f14b459763f605d584e5e1cb7e55d185f9102619c2172`, 1448 × 1086.
- Uses unchanged compact V6.15 lower illustrated information panel, blue badge, nameplate, yellow item label, white QR frame and foliage.
- Render module: `dino07_match_approved_v615_style.py` with `compact_source_locked_v615.py`.
- Print output is a QA-only 97 mm width A4 proof. Tests use MIRA, KRISHNAANSH, ZOE (blank item), and AARAV.
- Human approval of **DINO-07**: PENDING.
- Historical exact DINO-07 integrated composite: NOT VERIFIED. Cutline: PROVISIONAL.
- Real QR, separated vector text/QR layers, printer-certified die-cut, physical print/QR tests: PENDING.

No production checkout or dispatch authorization.

## DINO-07 executed QA results

GitHub Actions [46262221891](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46262221891) completed successfully; generated artifact `DINO_07_V615_COMPACT_REVIEW_ONLY`.
- Registered pink long-neck source artwork SHA256 matched `3e7701368a1804a6640f14b459763f605d584e5e1cb7e55d185f9102619c2172`, 1448×1086 px.
- Compact V6.15 preview `DINO_07_MIRA_QA.png` visually inspected: pink long-neck character with eggs, illustrated blue nameplate, star badge, yellow item label, QR panel, footer and foliage all visible.
- Four name/item cases (MIRA, KRISHNAANSH, blank-item ZOE, AARAV) and all four composite sample QR scans: PASS.
- Independent QR scan from A4 PDF: PASS.
- Digital proof: 97×110.832 mm. Provisional 1.5 mm cut contour, one connected component; cutter certification NOT established.
- Layout matches the earlier compact, scenic-upper-panel visual direction, not an original historic DINO-07 exact-composite certificate.
- Status: **DINO-07 PENDING USER VISUAL APPROVAL / NOT COMMERCIALLY PRINT APPROVED / NOT FOR DISPATCH**.
