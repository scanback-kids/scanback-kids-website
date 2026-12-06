# Space Adventure — approved Nov 12 visuals and V6.15 exact-source gate (2026-12-06)

## User correction is authoritative

User supplied **ten original integrated 1254×1254 PNG references**, each showing its own 3D subject, curved white outer die-cut, purple/blue galaxy field, illustrated heading/banner, white name capsule, yellow item capsule, and original illustrated QR panel. The earlier automated candidate `build_space_batches.py` generated a **different generic blue-base composition**, not the user-approved design. It MUST NOT be called V6.15 approved or reused for SPACE-11–20.

## Actual implementation in this review branch

- `approved-space-01-10-reference-manifest.json`: ten exact user-provided PNG SHA-256 hashes, dimensions, motif-specific numbering and approved visual identity; user concept approval only.
- `render_approved_space_01_10.py`: per-design plate-interior coordinates, editable customer text, actual test QR with quiet zone, test PNG and 97 mm A4 PDF QR scan, fail-closed checksum guard. No artwork regeneration or generic scene replacement. This is a **separate dynamic overlay**, not a recovered historical layered renderer or approved printer-cut path.
- `.github/workflows/space-approved-reference-01-10.yml`: the reproducible gate. [Workflow 47648989593](https://github.com/scanback-kids/scanback-kids-website/actions/runs/47648989593) currently **FAILS CLOSED** because the ten approved PNG binary files are not yet present in `print-renderer/space-v615/approved-visual-references/`. This prevents silent fallback to unrelated catalog images.
- The complete user-uploaded binaries and passing local outputs are available as a separately prepared downloadable review ZIP in the conversation, but **the binary PNGs have NOT been committed to GitHub**. Manifest hashes alone do not provide the required bytes. Do not claim GitHub proof QA success until the PNGs are installed and CI passes.
- Superseded `.github/workflows/space-v615-batches-review.yml` automatic execution has been disabled, to prevent further generic proofs being mistaken for the approved visuals.

## Next batch SPACE-11–20

NO approved design-specific standalone integrated PNGs for SPACE-11–20 have been supplied in this correction. Do not use the earlier generic composites as final artwork. The next batch should use this same **approved illustration + editable name/item/QR + per-design contour** method, with per-design SHA-locked integrated artwork binaries and its own human visual approvals before QA certification.

## Commercial safety

Review branch only. SAMPLE QR ONLY. No real item QR, payment enablement, printer-approved die-cut, commercial printing or dispatch. Never merge this change to production main without explicit user approval.

## Original PNG recovery and byte verification — 2026-12-06 follow-up

- Reopened the exact ten Nov 12 user-uploaded original PNG binaries; each is 1254×1254.
- Verified each original PNG byte-for-byte against the exact SHA256 recorded in `approved-space-01-10-reference-manifest.json`: **10/10 PASS**.
- Uploaded the 10 original unchanged PNG binaries into a private ChatGPT Space staging Page with persistent file access, retaining all original SHA256 receipts.
- Prepared a repository-ready ZIP preserving target paths `print-renderer/space-v615/approved-visual-references/SPACE-01_APPROVED_VISUAL_REFERENCE.png` through `SPACE-10_APPROVED_VISUAL_REFERENCE.png`, with manifest and verification record.
- **GitHub binary upload NOT yet completed:** the connected GitHub writer only accepts inline UTF-8/base64 content, not local container file paths or private file references, and the container's network has no GitHub DNS access. A locally checked ZIP or private file upload does not mean the binaries are on this review branch.
- The fail-closed GitHub reference workflow remains blocked pending actual binary presence. Keep the source hashes and gates unchanged until a real GitHub commit containing all ten original PNGs is verifiably present.
- The transfer ZIP is a conversation artifact, not a public download URL. Do not commit a URL token or private Page locator to the repository.
- **PRODUCTION MAIN UNCHANGED / SAMPLE QR ONLY / NO PAID CHECKOUT / NO REAL QR / NO COMMERCIAL PRINT / NO DISPATCH**.
