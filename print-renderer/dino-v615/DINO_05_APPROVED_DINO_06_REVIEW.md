# Dinosaur V6.15 — DINO-05 visual approval, DINO-06 review

**Branch:** `review/v615-96-production-integration`. Production `main`, paid checkout, real QR allocation, commercial printing, and dispatch are not modified.

## DINO-05
- **User approved DINO-05's compact V6.15 visual composition**, on November 29, 2026.
- Approved identity is red flying Pterosaur; the source-locked artwork and compact V6.15 illustrated nameplate, yellow item label, star badge, footer, and white QR panel remain unchanged.
- Previous DINO-05 digital QA and A4 QR check passed: [workflow 46261337666](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46261337666).
- **Status:** VISUAL APPROVED, DIGITAL QA PASS, commercial print **NOT APPROVED**, NOT FOR DISPATCH.

## DINO-06
- Approved source illustration identity: blue spiked dinosaur.
- Source: `assets/print-masters/dino/06.webp`, SHA-256 `47fd5199f0832f9fd8fe9d39bbb68210189b914083e2d22fdd59962a3b17c1d6`, 1448 × 1086 px.
- Renderer: `dino06_match_approved_v615_style.py` using `compact_source_locked_v615.py`. Only source art and sample QR identifier change; same restored compact V6.15 styling as DINO-02/03/04/05.
- Four sample scenarios: MIRA/School Bag; KRISHNAANSH/School Water Bottle; ZOE/(blank); AARAV/Water Bottle.
- Full source image proportionally contained, although peripheral pixels may be masked by the existing V6.15 cut silhouette.
- **Visual approval pending**. No historical exact-match certification or vendor cutter approval.

## Remaining print readiness gates
Verify production QR allocation, separate editable customer text and QR layers, vendor cutter geometry and safety margin, physical print/substrate and printed QR scan. A successful digital QA does not automatically satisfy these.

## DINO-06 executed results
- [GitHub Actions run 46261949070](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46261949070) completed successfully.
- Approved blue spiked dinosaur artwork checksum matched registered SHA256; its 1448 × 1086 source dimensions passed.
- All four dynamic name/item cases passed, including blank item; all four composite QRs decoded.
- Independent QR decode from the actual 97 × 110.832 mm A4 PDF passed.
- Proposed outline: 158 vertices, one connected component, nominal 1.5 mm offset. Not vendor-approved.
- Image proof visually inspected: recognisable blue spiked dinosaur, original V6.15 compact blue nameplate/yellow item panel, QR and badge present. The compact source is presented as scenic rectangular artwork above a separate scalloped lower label region, consistent with the user-approved earlier compact layout; not asserted to be object-traced.
- **Status: DINO-06 VISUAL APPROVAL PENDING; NOT FOR DISPATCH.**
