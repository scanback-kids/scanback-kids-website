# ScanBack Kids — Production Integration Gate (2026-12-20)

## Status
**BLOCKED FOR COMMERCIAL PRINTING, PAID CHECKOUT AND DISPATCH.** This checklist does not activate production printing, deploy code, allocate live QR stickers or change order records.

## Source
- Submitted archive: `space integrated artwork.zip`, SHA-256 `2260eace417f2f8a625fe2ac6296f3524f4bcbc2fb8ec622bcdf2c0eded70f5d`.
- All 24 Space proofs have PNG and A4 PDF; archive and nested ZIP pass integrity tests.
- 23/24 QR patterns independently decode from cropped PNGs. SPACE-09 passes when scanned with an adequately wide crop; SPACE-16 does not decode.
- SPACE-11–14 binaries match the locally archived, visually approved review proofs by SHA-256.
- SPACE-16 requires QR replacement and populated name/item fields; SPACE-23 contains visible `SAMPLE` lettering and the generic title `SPACE-23`.
- SPACE-01–10 batch QA records report the original historical generator was not recovered, with visual overlay review still pending.
- See `prepress/SPACE_24_USER_UPLOAD_AUDIT_20261220.json`.

## Repository baseline and change control
- Production branch: `main`.
- Review branch: `review/v615-96-production-integration` (409 commits ahead before this main-only audit update).
- Draft PR #3 is currently unmergeable; its own description lists failing QR/cutline tests and explicitly says **DO NOT MERGE/DEPLOY**.
- Do **not** fast-forward, force-push or squash all review commits into `main`. All 96 intended designs need a verified provenance/approval map.

## Required production work (sequence)
1. **Asset identity / manifest:** map Space, Rainbow, Sports, Dino IDs 01–24 each to original SHA, exact approved integrated PNG SHA, renderer, version, owner approval and real QR mode. Confirm every required binary is committed at the correct path.
2. **SPACE-16 + SPACE-23 corrections:** repair the corrupted QR and fix placeholder/sample fields; re-run PNG and rendered A4 QR tests at minimum physical size.
3. **Cross-theme QA:** verify all 96 edited fields, long and blank labels, organic contour/cutter path, safety margins, 97mm physical dimensions and A4 PDF equivalence. Historical Sports-02 / Sports-08 QR and SPACE-17 / DINO-01 / Sports-08 contour failures must be rechecked and resolved against current artwork.
4. **Customer/website regression:** home, theme selection, 6/12/24 packs, mix-and-match, live preview, draft-save, auth, RLS, parent dashboard, My Orders, active/inactive finder, CAPTCHA, email/WhatsApp notification, payments test-mode, webhook idempotency, Shiprocket sandbox/test dispatch, mobile.
5. **Backend release controls:** enforce non-live checkout and dispatch server-side, not by UI flag alone. Distinguish test QR from unique real owner/item QR. Do not enable paid checkout before secure payment, fulfillment and legal readiness review.
6. **Selective integration:** create a new feature branch from current `main`. Cherry-pick or rebuild only reviewed V6.15 renderer modules, exact approved binaries, manifests and tests; CI and preview validation required. Leave old development/rejected generators unshipped.
7. **Release:** owner explicitly approves deployment and commercial flags only after physical print-and-scan, production QR privacy and dispatch validation.

## Immediate main website findings
- `shop.html` includes a **Razorpay TEST checkout** panel and legacy client-side flows.
- `index.html` provides the current home/dashboard interface; a standalone `dashboard.html` was not found on `main` at audit time.
- Earlier PR #1 and PR #2 for public-site changes remain open. Review them rather than assuming their proposed changes are live.
- No production website code or payment flags were modified by this audit.

## Next safe change
Build an isolated staging branch from current `main`, consolidate proven artwork manifest and renderer, and run test checks on a protected deployment. Maintain all commercial release gates until explicitly approved.
