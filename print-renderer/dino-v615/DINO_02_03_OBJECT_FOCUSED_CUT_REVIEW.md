# ScanBack Kids V6.15 — DINO-02/03 object-focused die-cut review

**Branch:** `review/v615-96-production-integration` (production protected).  
**GitHub Actions verified run:** [46253311704](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46253311704)  
**Artifact:** `DINO_02_03_COMPACT_UNCROPPED_V615_QA`

## Design decision
- User previously **approved the visual composition direction** for DINO-02 purple Triceratops and DINO-03 orange Stegosaurus.
- User requested a sharper contour focused on *dinosaur silhouette, nameplate, item label, QR barcode and essential decorative elements*, rather than keeping the entire scenic perimeter.
- This change is **die-cut proposal only**; the user has **not approved this new contour** yet.

## Implemented
- New object-specific conservative polygon profiles in `object_focused_diecut.py` for both designs, with explicit key anatomy landmarks (horns, frill, tail and paws for DINO-02; highest/rear plates, snout, tail and paws for DINO-03).
- Connected material stock bridge joining subject, approved V6.15 nameplate, blue badge, item label, footer and QR white panel. Trim preview **actually masks out** scenery beyond the new contour.
- Smooth connecting transition, nominal 1.5 mm offset, white safety edge, separate magenta cutline SVG, die-cut overlay, transparent-trim PNG and A4 proof with working sample QR.
- Source WebP / catalog illustrations are unchanged; full original source image is proportionally placed before the new **intentional peripheral cut**.
- Test strings: MIRA / School Bag, KRISHNAANSH / School Water Bottle, ZOE / blank item, AARAV / Water Bottle.

## QA results

| Check | DINO-02 | DINO-03 |
|---|---:|---:|
| Approved artwork identity checksum | Passed | Passed |
| QR decodes from trimmed A4 proof | Passed | Passed |
| Subject anatomy landmarks inside stock | 7/7 | 7/7 |
| One connected cutline | Passed | Passed |
| Header min corner clearance | 8.366 mm | 8.366 mm |
| Nameplate min corner clearance | 13.767 mm | 13.767 mm |
| Item label min corner clearance | 5.942 mm | 5.942 mm |
| QR panel min corner clearance | 3.179 mm | 3.179 mm |
| Badge min corner clearance | 2.223 mm | 2.223 mm |
| Footer min corner clearance | 2.397 mm | 2.397 mm |
| Human approval of new die-cut proposal | Pending | Pending |
| Supplier verified cut geometry | Pending | Pending |
| Commercial print approval | Blocked | Blocked |

**Caution:** These are manual subject-safe review polygons, **not** pixel-accurate dinosaur segmentation or historically recovered V6.15 die-cut paths. Small scenic regions intentionally remain around the dinosaur. The original V6.15 lower integrated decoration is preserved. Digital checks do not substitute for a physical printer test.

**No merge to main, real QR activation, checkout, printing or dispatch.** Proceed to DINO-04 visual composition only after user decides on the new die-cut direction.
