# ScanBack Kids V6.15 — DINO-19 visual approval / DINO-20 review

**Protected branch:** `review/v615-96-production-integration`. No production activation.

## DINO-19 — approved visual, registry artwork identity
User explicitly approved the **green spiked Dinosaur DINO-19 compact V6.15 visual composition** rendered from `assets/print-masters/dino/19.webp` in the previous 3D-master proof. Registered file SHA256 `efa622b648677eefca329bd6cfa317c84b8b6bbea5f9a5b7f272176875499292`. QA workflow [46468456009](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46468456009) passed dynamic text cases and sample QR scanning.

This approval explicitly resolves **which image to use in the new DINO-19 visual composition**, but does **not** establish that the green 3D image is the historically original Orange Pachycephalosaurus from the V6.15 batch. Keep provenance discrepancy in `DINO_19_3D_MASTER_IDENTITY_CONFLICT.md` for reconciliation; no silent renaming or overwrite of historical source. Do not mark the earlier orange artwork approved under the new image choice.

**DINO-19 status: USER VISUAL APPROVED (registered 3D artwork source) / HISTORIC IDENTITY MATCH NOT CERTIFIED / SAMPLE QR ONLY / PRINT, CHECKOUT AND DISPATCH BLOCKED.** Previous provisional cutter connected component issue also remains unresolved.

## DINO-20 — source-verified candidate
- User authorized continuation to DINO-20 using its registered 3D file and historical V6.15 reference with unchanged approved compact lower label and QR system.
- 3D registry maps `assets/print-masters/dino/20.webp` to SHA256 `5e3363b3316766fd498533b4c61e94288ea9bde2e6081357de47c1f3a38571c8`, dimensions 1199×1312px (portrait). The historical config calls DINO-20 **Sunset Styracosaurus**, item **Toy Box**.
- Review script `dino20_3d_master_compact_v615.py` explicitly verifies the 3D artwork SHA and historical source identity file in the original batch, while using the approved DINO-11 V6.15 illustrated nameplate, star, item and sample QR. 3D image is contained proportionally; it must be visually checked because portrait artwork may appear differently in the compact wide artwork region.
- **DINO-20 not user visually approved.** It cannot be declared original historic exact-match without additional evidence.

## Production gates
Editable production name/item/QR layers, real allocated QR, supplier cutter/bleed and physical print QA pending. Paid checkout, commercial printing and dispatch remain BLOCKED; do not merge review branch into `main`.

## DINO-20 rendered QA and unresolved illustration identity

- Registered 3D source `assets/print-masters/dino/20.webp` SHA256 `5e3363b3316766fd498533b4c61e94288ea9bde2e6081357de47c1f3a38571c8` passed, 1199×1312px. Historic original V6.15 integrated reference `.../dino/20.webp` SHA256 `33f535d0378a47221902f6c5412b81f429b6839cbc6568582e9d701e2e6ad3f0` is also verified and locked.
- User-requested original 3D folder art renders an **orange, spotted LONG-NECK dinosaur**. It is **NOT the same character as the original V6.15 design title Sunset Styracosaurus** (horned dinosaur). Treat this as an unresolved source-to-catalog identity mismatch, do not certify historic composition exact-match or claim the artwork is visually identical.
- Initial no-crop portrait source centered poorly (large blank white space); refined `dino20_3d_master_compact_v615.py` centers the full portrait dinosaur with gently blurred side fill from the same source, no animal crop. A mild horizontal transition above the label remains consistent with compact approach.
- [GitHub workflow 46469980564](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46469980564) passed registered 3D SHA, four name/item fit and sample QR cases, sample QR from A4 PDF, 97×110.832 mm digital dimensions, one connected alpha component, provisional 1.5mm offset cutline (158 vertices). Follow-up fail-closed historic SHA run [46470202075](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46470202075).
- **DINO-20 visual approval PENDING**; mapped registered 3D candidate only. No historic exact-match certificate, no supplier die-cut certification, no allocated production QR, no dispatch.
