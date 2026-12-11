# ScanBack Kids V6.15 — DINO-15 visually approved, DINO-16 under review

Branch: `review/v615-96-production-integration`. No production deployment or merge, no paid checkout, real customer QR allocation, commercial print or dispatch.

## DINO-15 — user's visual approval recorded

On November 30, 2026, user approved **DINO-15 Blue Long-Neck Dinosaur** compact V6.15 visual composition and authorized DINO-16 next using verified original art and unchanged compact layout. This is **visual composition approval only**, not approval for commercial print or dispatch.

Historical source: `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/15.webp`. Locked source SHA-256 `38821770fb3fdce8dd6e89a1004e2d6077475d26055aa969f9fa9fd55ba51d8e`. Provenance and four sample text/QR scenarios verified by [GitHub run 46458598058](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46458598058), including actual A4 sample QR decode.

**DINO-15 status: VISUAL APPROVED / DIGITAL QA PASSED / NOT FOR COMMERCIAL PRINT / NOT FOR DISPATCH.**

## DINO-16 — original Blue Spinosaurus QA candidate

Historical V6.15 config `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/16.json` identifies title **Blue Spinosaurus**, original asset filename `cheerful_spinosaurus_lagoon_sticker.png`, default item **Sports Kit**. The renderer `dino16_reference_compact_v615.py` reads historical master `batch_dino_11_20/public/assets/print-masters/dino/16.webp`, not an unverified catalog substitution.

Uses prior user-approved compact V6.15 styling: upper historic original region resized to compact 1122×875 without clipping its top-region content, lower approved DINO-11 illustrated strip with nameplate, item label, badge, QR white panel and footer. This is not pixel-exact full-height historical composition. Dynamic scenario checks MIRA/Sports Kit, KRISHNAANSH/School Water Bottle, ZOE/blank item, AARAV/Sports Kit. Sample QR only.

**DINO-16 visual approval pending.** Physical printer cut tolerance/bleed, printed QR scan, allocated production QR, individual editable customer text & QR production layers remain pending. Commercial printing and dispatch stay blocked.

## DINO-16 SHA-locked digital QA results

- Historical Blue Spinosaurus original SHA-256 `a8e569d66600ac8d8a3820fe5561a7c3180df918cb6b823876d67e460b1ca37d` verified from original V6.15 `16.webp` and pinned to stop source drift.
- GitHub Actions final [run 46460140412](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46460140412) executed successfully with locked SHA and proof QA.
- Four scenarios pass name/item fitting and sample QR checks: MIRA/Sports Kit, KRISHNAANSH/School Water Bottle, ZOE/blank item, AARAV/Sports Kit; sample QR also decoded from the rendered A4 PDF.
- Preview inspected: blue and orange Spinosaurus with prominent sail, smiling face and claws, fish and jungle lagoon; illustrated V6.15 nameplate, yellow Sports Kit panel, blue badge and white QR frame intact. A horizontal artwork-to-label transition remains visible, consistent with earlier compact adaptations but not a pixel-exact historical source recreation.
- Digital proof width 97 mm, compact height ≈110.832mm. Connected provisional cutline, 141 vertices, conceptual 1.5mm offset. No supplier cutline approval.
- **DINO-16 status: USER VISUAL APPROVAL PENDING / SAMPLE QR ONLY / PRINT AND DISPATCH BLOCKED.**
