# SPACE-01–10 exact approved PNG binary recovery — QA checkpoint

Date: 2026-12-08

## Completed
- User uploaded all ten exact approved integrated PNG artwork images to GitHub in commit `a0ade3de6b23a93e52964fe4282ff98eefdfce40`.
- The uploads were at the parent space-v615 directory rather than renderer expected `approved-visual-references/`; the ten existing Git blob objects were moved without changing bytes in `ea141e4aefdccb2ef02541312fbda7def2fe0e8c`.
- Compared each blob Git SHA-1 against independently computed SHA-1 of the user-supplied PNG bytes; **10/10 exact matches**.
- [GitHub Actions initial exact-reference run 47667920568](https://github.com/scanback-kids/scanback-kids-website/actions/runs/47667920568) SUCCESS, 10 PNG reference SHA-256 passes, 40 PNG QR tests and 10 A4 PDF QR decode tests.
- Further checked and adjusted per-design name/item/QR overlay interior positions in renderer commit `7a3e5a3a34ed7cafe7c9fdb8a6d94b556a7dce6f`. [Refined QA run 47985666548](https://github.com/scanback-kids/scanback-kids-website/actions/runs/47985666548) SUCCESS. Artifact `SPACE_01_10_APPROVED_REFERENCES_REVIEW_ONLY`: 61 files (40 personalized PNGs, 10 A4 PDFs, 10 per-design reports and batch report). 10 design reports, 40 cases, 10 A4 QR checks pass.
- The raster art is the *approved visual reference*, not a recovered layered print master. The replacement names/QR pass functional digital QA; the final personalized overlay visual is **NOT yet user-approved as exact layout**. In particular, review typography plate seams/rectangle infills and original die-cut cutline physical readiness separately. Passing QR is not a certification of pristine visual identity or vendor print approval.
- SPACE-11–20 source paths and Git object SHA-1 hashes have been registered in `SPACE_11_20_APPROVED_REFERENCE_SOURCE_GATE.json`. Both source families available; 11–20 unique integrated artworks are still **pending**. Do not substitute old generic blue-panel proofs as approved compositions.

## Production status
SAMPLE QR ONLY. USER VISUAL APPROVAL OF DYNAMIC OVERLAY PENDING. COMMERCIAL PRINTING BLOCKED, REAL QR ALLOCATION BLOCKED, PAID CHECKOUT BLOCKED, DISPATCH BLOCKED. Production `main` not modified.
