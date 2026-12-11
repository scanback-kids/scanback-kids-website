# ScanBack Kids — Dinosaur 01 and 02 — V6.15 review-stage ledger

**Branch:** `review/v615-96-production-integration`. Production checkout, dispatch and `main` unchanged.

## DINO-01 — user decision and observed QA

- **User decision:** The user explicitly approved **DINO-01 V6.15 visual composition** with the approved **green T-Rex** and instructed that print-readiness checks should proceed. This is a **visual composition approval only**; not an approval of commercial print or dispatch.
- **Approved V6.15-style layout source:** the illustrated nameplate, blue circular star badge, yellow item label, QR frame and foliage from the existing DINO-11 V6.15 source master. An authentic historic DINO-01 integrated composition was not recovered, so **historical exact-match certification remains unavailable**.
- **Digital QA evidence:** successful GitHub Actions run [46248145072](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46248145072) generates the proof and runs `verify_dino01_print_gates.py`. A4 PDF measured **97.000 mm wide × 121.207 mm high**. Sample QR decoded after rasterizing the PDF. MIRA, KRISHNAANSH, ZOE (blank item) and AARAV passed existing name/item tests. Current sampled QR-frame corner-to-cut-outline clearance is approximately **1.663 mm**.
- **Remaining commercial blockers:** sample URL not a real allocated QR; A4 artifact rasterizes the name/item/QR into a main sticker image rather than retaining their independent print-editable vector layers; illustrated contour is not a printer-approved dedicated cut vector; physical substrate, bleed and printed QR scan not tested. The old historic DINO-01 exact layout cannot be certified.
- **Status:** **VISUAL-APPROVED / DIGITAL-QA-PASSED / NOT PRINT-APPROVED / NOT FOR DISPATCH**.

## DINO-02 — development stage

- **Identity:** approved purple Triceratops catalog artwork. Reject the old mismatching `dino-purple` legacy composition.
- **Layout:** independent reconstruction using the same verified DINO-11 illustrated V6.15 label-template family. This is a new composition, not a recovered historical DINO-02 match.
- **Review renderer:** `print-renderer/dino-v615/dino02_match_approved_v615_style.py`; generated proof and text/QR tests through GitHub Actions.
- **Approval:** **PENDING VISUAL REVIEW**. The user has not approved DINO-02.
- **Commercial print:** **BLOCKED** until real allocated QR, supplier cut geometry, physical print/material tests, and editable proof workflow requirements pass.

## Rules

Do not interpret a successful digital QA workflow as historical exact-match certification, final print approval, enabled paid checkout or dispatch authorization. Continue single-design visual QA, with explicit human approval between DINO designs.
