# Dinosaur V6.15 approval ledger — 02, 03, 04

Review branch: `review/v615-96-production-integration`. No main/paid checkout/dispatch changes.

## DINO-02 and DINO-03
The user **approved** the restored **original compact V6.15 no-crop visual and earlier die-cut direction**, after repeated reverts. The active implementation is `compact_source_locked_v615.py` restored at commit `868db7e513458f1965943eed0285b5e9ef977200`.

- DINO-02 approved blue/purple Triceratops illustration and DINO-03 approved orange Stegosaurus illustration.
- Visible V6.15 label arrangement is based on the actual approved Dino-11 illustrated lower region: blue badge, nameplate, yellow item capsule, white QR zone, ScanBack footer and foliage.
- Approval pertains to visual direction only. Both remain **NOT COMMERCIAL PRINT APPROVED**, with vendor cutter path, real QR, separated print layers and physical print checks pending.

## DINO-04 — user-approved compact V6.15 composition
- Source: `assets/print-masters/dino/04.webp` checksum `74a8c474b7591234ea449c46c20c06a2d0de4afc5ebd4cb624824521d74cbccc`; approved blue long-neck dinosaur (1448 × 1086).
- Renderer uses the current approved `compact_source_locked_v615.py` module plus DINO-04 identity wrapper.
- Source proportionally placed in 1122×842 scene without an ImageOps.fit cover crop; **the sticker's alpha silhouette may mask peripheral art**.
- Completed QA: [GitHub Actions run 46260057641](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46260057641). Four QR and dynamic name/item tests pass (MIRA, KRISHNAANSH, ZOE blank item, AARAV).
- Independent reviewer additionally decoded sample `https://example.com/scanback-qa/DINO-04` from the actual 97 mm A4 PDF by cropping the QR area and rasterizing at 300+ DPI.
- Digital preview 97 mm × 110.832 mm. Provisional 1.5mm external SVG outline.
- Raw alpha segmentation found 1 dominant connected sticker body and 1 **isolated pixel**. Small island must be removed for a reliable physical cutting path. The SVG's largest outer contour excludes the isolated pixel by design; certify cutter geometry separately.
- DINO-04 visual approval: **APPROVED BY USER** on November 29, 2026 (compact V6.15 style). This does NOT approve commercial printing. Small die-cut alpha island (area 1–2 pixels) has been addressed in shared renderer by filtering only isolated alpha components at or below two pixels; the regenerated QA must verify output.
- Historic pixel-identical original integrated composition and original cutter path: **NOT CERTIFIED**.
- Payment, dispatch, real customer QR, and printer cutting: **BLOCKED**.

## Review requirements for DINO-04
Confirm the blue dinosaur's neck/head/body/feet are intact, no undesired scene crop, nameplate and item text fit, white QR panel and safe zone, botanical illustrated perimeter and side-by-side resemblance to DINO-02/03 compact design. DINO-05 was authorized by the user after DINO-04 visual approval; it must receive its own review and QA before being marked approved.

## DINO-05 — active review candidate
- Approved standalone illustration identity: red flying Pterosaur; source SHA-256 checked through the geometry registry by the new DINO-05 renderer.
- New one-at-a-time wrapper: `dino05_match_approved_v615_style.py` used by the approved compact `compact_source_locked_v615.py` composition workflow.
- User visual approval: **PENDING**; die-cut and QR output remain samples pending human review.
- No production checkout, dispatch, real QR allocation, physical print or vendor cutter approval.
