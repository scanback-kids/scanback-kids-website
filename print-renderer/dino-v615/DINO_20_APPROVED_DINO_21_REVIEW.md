# ScanBack Kids V6.15 — DINO-20 visual approval and DINO-21 proof development

Branch: `review/v615-96-production-integration`. This is a **review-only approval register**. The production `main` branch, checkout, real QR issuance, commercial printing, and dispatch must not change.

## DINO-20 — USER VISUAL APPROVED

The user explicitly approved the **DINO-20 orange long-neck dinosaur integrated V6.15 visual composition** created after uploading `DINO-20.png`, including continuous jungle/sunset landscape, a close-fitting organic white edge, blue nameplate, yellow item-label capsule, star badge, white QR region and ScanBack Kids footer. The user authorized the next item DINO-21.

This is **visual direction approval only**. The approved concept image was generated in the conversation and **has not been committed as a verified binary master to the repository**. It is NOT yet a technically certified V6.15 commercial master, QR, or die-cut; do not falsely mark the earlier DINO-20 organic GitHub output (which failed strict visual match) as approved exact-match proof.

DINO-20 registered 3D artwork `assets/print-masters/dino/20.webp`, SHA256 `5e3363b3316766fd498533b4c61e94288ea9bde2e6081357de47c1f3a38571c8`, was used as artistic source in development. Historical title Sunset Styracosaurus differs from the visually chosen long-neck character; keep that discrepancy open without rewriting the historical reference. Historical exact-match remains **NOT CERTIFIED**.

**DINO-20 status:** VISUAL CONCEPT APPROVED / MASTER BINARY NOT RECORDED / PRINT APPROVAL PENDING / SAMPLE QR ONLY / NOT FOR DISPATCH.

## DINO-21 — registered 3D source, visual proof pending
- Approved-folder analogue in this repository: `assets/print-masters/dino/21.webp`; register SHA256 `811f05353c71afcfdde4078eeeae4bd07b3efb91e7f9be4298209946a59729b3`; registered size 1672 x 941.
- Source registry `print-renderer/v615_96_geometry_registry.json` reports `source_original_sha256` `de9b20ec5e269d43f353e0a35e30568c06cb502149691d27b34fca67031bc327`, but the original composite path, actual file and geometry are missing from that register.
- No `batch_dino_21_24` V6.15 historical reference folder is available under `print-renderer/ScanBack_V6_15`. Consequently historical original artwork **cannot currently be file-verified**; no exact-match certification is asserted.
- Use the registered 3D artwork only, with the existing authenticated DINO-11 illustrated V6.15 lower panel, provisional white contour and actual SAMPLE QR generated in code. 97mm A4 proof, dynamic names/items and blank label must pass review QA before visual signoff.
- User visual approval for DINO-21: PENDING.

## Release gates
Never enable production checkout, real customer QR allocation, manufacturing, or dispatch based on these QA proofs. Editable customer text/QR layers, historical master identity, bleed/print media, supplier-validated cutline and physical sample QR scan remain pending.

## DINO-21 executed and visually inspected digital proof

- First [GitHub run 46475520548](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46475520548) passed renderer QA but **failed visual inspection** due to a large blank band between scenic illustration and V6.15 lower header. This output is not the approval candidate.
- Corrected source-fitting logic fills the full upper panel with the authenticated registered art, **without crop**, by resizing 1672×941 into 1122×875. This **changes original aspect ratio**; no pixel-exact original master identity certification is claimed. The previously approved nameplate, badge, item and QR positions are unchanged.
- Final [GitHub QA 46476132244](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46476132244) succeeded with registered SHA `811f05353c71afcfdde4078eeeae4bd07b3efb91e7f9be4298209946a59729b3`, 4 label cases (MIRA, KRISHNAANSH, ZOE blank item, AARAV), and both composite and A4-PDF sample QR scans.
- Final QA artifact `DINO21_3D_MASTER_V615_QA_ONLY`: `DINO_21_MIRA_QA.png`, `DINO_21_97MM_A4_QA.pdf`, `DIECUT_REVIEW_ONLY.svg`, `DINO_21_QA_REPORT.json`. Provisional outline 182 vertices, **one connected component**, nominal 1.5 mm offset, NOT vendor approved.
- Visual inspection: registered artwork depicts orange Triceratops-like horned baby dinosaur with eggs, waterfall and volcano. Full figure visible. Nameplate, School Bag item panel, star badge, white QR scanning region and footer visible.
- **Remaining visual limitation**: art-to-nameplate seam is still evident and the integrated visual differs from user-approved DINO-20 reference concept; DINO-21 remains a *digital proof*, not yet approved for visual composition. The wide scenic original was vertically stretched to close the gap, which merits explicit user review.
- **DINO-21: NOT VISUALLY APPROVED / NOT HISTORICALLY EXACT-CERTIFIED / NO COMMERCIAL PRINT / NO DISPATCH.**

## DINO-21 correction retry — 2026-12-03

- Commit: `39dfbb8ae39a188dc04ff66c9cf5e7991fa87128` on review branch only.
- [QA run 47039684457](https://github.com/scanback-kids/scanback-kids-website/actions/runs/47039684457): SUCCESS; artifact `DINO21_3D_MASTER_V615_QA_ONLY`.
- Visual inspection of the newly downloaded `DINO_21_MIRA_QA.png`: previously mirrored duplicate dinosaur/horn in upper sky **removed**. Header `This item belongs to` now displays clearly over an opaque white capsule and does not overlap the foliage. Character, blue nameplate, yellow item label, white QR region and footer visible.
- QA report: all four name/item cases passed; SAMPLE QR decodes from sticker and A4 PDF; cutline one connected component with 182 vertices and nominal 1.5 mm review offset.
- **Caveat:** full scenic source was vertically adapted to 1122x875; original 1672x941 aspect ratio is not preserved. Top of 3D illustration meets organic trim closely. Historical composite still missing, exact identity/layout certification not claimed.
- Status: **CORRECTION COMPLETED / DIGITAL QA PASSED / AWAITING USER VISUAL APPROVAL / SAMPLE QR ONLY / COMMERCIAL PRINT AND DISPATCH BLOCKED**.
- Do not advance DINO-21 to commercial approval or treat DINO-22 as approved without separate review.

## DINO-21 user-requested reduced stretch and uncropped top — 2026-12-03

- User rejected previous tall/stretch appearance and requested keeping the dinosaur head fully visible before DINO-22.
- Current candidate renderer: commit `2796747b6d30fc5ff398652ed1087548f9392640`; [workflow run 47040863433](https://github.com/scanback-kids/scanback-kids-website/actions/runs/47040863433) completed successfully.
- This candidate uses a **1.25x vertical adaptation relative to proportional fit**, down from approximately 1.38x; it draws the complete scene with the original top row visible and a small source-edge-colored headroom, no mirrored horn. Artwork is still vertically rescaled; **do not call it exact aspect preserved**.
- The rendered MIRA image was visually inspected: triceratops head and both large horns visible within the upper irregular contour, clearer seamless upper blue sky, restored illustrated nameplate/item/QR/footer. Horns approach the organic die-cut edge and require final human approval.
- Automated proof QA passed; SAMPLE QR ONLY and provisional 1.5mm cutter outline.
- Status: **NEW BALANCED VISUAL CANDIDATE / USER APPROVAL PENDING / HISTORICAL EXACT MATCH NOT CERTIFIED / PRINT & DISPATCH BLOCKED**. DINO-22 may be prepared but is not approved.

## DINO-21 user visual approval — 2026-12-03

**EXPLICIT USER APPROVAL RECEIVED:** "I approve the latest balanced DINO-21 V6.15 visual composition." Approval applies **only** to the balanced 25%-height-adapted candidate rendered at commit `2796747b6d30fc5ff398652ed1087548f9392640`, GitHub Actions run `47040863433`, QA artifact `DINO21_3D_MASTER_V615_QA_ONLY`. No further visual substitutions or alterations are approved.

Status: **USER VISUAL APPROVED (DINO-21) / QA PASSED / HISTORICAL EXACT-MATCH NOT CERTIFIED / COMMERCIAL PRINT BLOCKED / REAL QR ALLOCATION BLOCKED / PAID CHECKOUT BLOCKED / DISPATCH BLOCKED**.

User explicitly authorizes beginning **DINO-22** with registered approved-folder 3D artwork and locked V6.15 composition, subject to separate identity validation, visual proof and approval.
