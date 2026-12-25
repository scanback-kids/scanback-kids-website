# ScanBack Kids V6.15 — DINO-21 visual approval and DINO-22 visual candidate

Branch: `review/v615-96-production-integration` only. **NOT FOR COMMERCIAL PRINT OR DISPATCH.**

## DINO-21 — user visual approved

On 2026-12-03, user explicitly approved the *latest balanced DINO-21 V6.15 visual composition* and authorized moving to DINO-22. Approved renderer commit `2796747b6d30fc5ff398652ed1087548f9392640`, QA workflow run `47040863433`. Approval register commit `0da402a1ba0679f4cf617f0e3efb787468b440c2`. This is a **visual composition approval**, NOT historical exact-match certification, QR production certification or commercial approval.

## DINO-22 — registered 3D source and reviewed digital proof

- Source: `assets/print-masters/dino/22.webp`, registered 1199×1312 pixels and SHA256 `395c281d182d2dc50668d440d0a01497cde16a622949256c7afc9f0bf54560c1`.
- Registry marks the original approved historical composite and design-specific geometry **missing**. The SHA validates the registered file, not historical visual/catalog identity; final comparison remains pending.
- Current renderer `print-renderer/dino-v615/dino22_3d_master_compact_v615.py` preserves full portrait source aspect and original illustration pixels, with a narrow alpha-masked organic upper area rather than stretching or using repetitive striped source-edge colors.
- Reuses authenticated V6.15 DINO-11 illustrated lower panel, dynamic blue nameplate, yellow item box, stars, white SAMPLE QR region, brand footer, and the clear `This item belongs to` heading.
- [Digital proof workflow 47041504363](https://github.com/scanback-kids/scanback-kids-website/actions/runs/47041504363) **SUCCESS**. Downloaded artifact `DINO22_3D_MASTER_V615_QA_ONLY`; visually reviewed MIRA proof. Full yellow-and-teal dinosaur, head, crest, feet, waterfall and foreground visible. Narrow portrait silhouette and straight-ish left/right scenic edges remain a **visual styling choice to confirm with user**, not a verified printer die-cut.
- QA report: four text cases (MIRA, KRISHNAANSH, ZOE blank item, AARAV) passed; SAMPLE QR decoded both sticker and A4 PDF; provisional 1.5mm cutline and one connected component; vendor signoff not obtained.
- **DINO-22: DIGITAL QA PASSED / USER VISUAL APPROVAL PENDING / HISTORICAL EXACT-MATCH NOT CERTIFIED / SAMPLE QR ONLY / NO COMMERCIAL PRINT / NO PAID CHECKOUT / NO DISPATCH**.

All customer QR allocation and checkout remain blocked; no production main branch changes.

## DINO-22 — USER VISUAL APPROVAL, 2026-12-03

User explicitly approved the revised image with the entire dinosaur head and crest visible and requested code update and progression to DINO-23. The approved in-conversation corrected illustration is **a rendered concept only**; its pixels have NOT been established as an exact replacement for the SHA-registered 22.webp binary. Do NOT claim the original master or updated renderer pixel-exactly reproduces that generated image.

Review-branch renderer commit `f1d62cd118831eeb01dcc96a7917a30cb4fd4d1e` increases top-clearance to 85px and prevents the historic DINO-11 upper-alpha mask clipping the head. Renderer QA and human same-image comparison remain pending until the updated workflow artifact is inspected.

**DINO-22 status:** USER VISUAL CONCEPT APPROVED / UPDATED IMPLEMENTATION REQUIRES EXACT VISUAL COMPARISON / PRINT MASTER NOT CERTIFIED / SAMPLE QR ONLY / NOT FOR DISPATCH. This approval does not authorize real QR allocation, checkout, commercial printing, or dispatch. User authorizes development of DINO-23 separately.
