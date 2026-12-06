# DINO-23 — integrated V6.15 renderer execution and limitations

## QA-only implementation
- Review branch: `review/v615-96-production-integration`.
- Integrated renderer commit: `57b43a1c3d1c4741714c2cb073b6aa2d3ea5531f`.
- [Successful GitHub Actions run 47616578291](https://github.com/scanback-kids/scanback-kids-website/actions/runs/47616578291).
- Actual proof artifact: `DINO23_3D_MASTER_V615_QA_ONLY` with `DINO_23_MIRA_QA.png`, `DINO_23_97MM_A4_QA.pdf`, `DIECUT_REVIEW_ONLY.svg`, `DINO_23_QA_REPORT.json`.
- Renderer reads SHA-locked `assets/print-masters/dino/23.webp` and authenticated DINO-11 V6.15 lower reference. All customer text and QR pixels are generated dynamically, separate from upper artwork. No screenshot of the approved generated concept is used as live QR production art.
- QA results from actual artifact: **MIRA, KRISHNAANSH, ZOE blank item, AARAV** name/item fits passed; SAMPLE QR decoded from image and actual 97mm A4 PDF; **one connected cutline component**, 144 vertices; 1.5mm provisional offset.
- Single white exterior keyline combines source artwork and V6.15 lower label into one mask and explicitly rejects additional disconnected components.
- **Visual caveat:** the generated user-approved integrated concept image is **not pixel-identical** to the programmatically rendered proof. A somewhat visible horizontal scene-to-label transition remains. Registered source is a standalone original, not a clean layered composite; no design-specific approved historical composite is available.
- Therefore **DINO-23 implementation QA passed, but exact approved visual appearance and commercial print master certification remain pending**. Do not mark as exact-match or printer-approved.
- **SAMPLE QR ONLY / no real customer QR issuance / no paid checkout / no commercial printing / no dispatch / production main unchanged**.
