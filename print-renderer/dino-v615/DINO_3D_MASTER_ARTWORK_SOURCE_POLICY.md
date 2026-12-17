# Dino V6.15: standalone 3D artwork sourcing and identity review

User instruction: **take the visual illustration from the approved 3D master folder of Dinosaur**, not from the older illustrated integrated label composition. Preserve the user-approved compact V6.15 badge, white/blue nameplate, yellow item label, white QR region and original die-cut visual direction.

## Registered candidate folder actually found in the review branch

`assets/print-masters/dino/01.webp` … `24.webp`. These are 24 standalone 3D images with registry SHA256 values at `print-renderer/v615_96_geometry_registry.json`. A directory literally named `approved-3d-masters/dino` was not found. **A registry checksum proves file identity, not that its illustration is correctly mapped to the approved catalog position.**

Audit evidence: [GitHub Actions 46469070256](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46469070256), artifact `DINO_01_24_REGISTERED_3D_MASTER_IDENTITY_AUDIT`, 4×6 labeled contact sheet and exact SHA256 listing.

## CRITICAL DINO-19 mismatch

- Historical approved DINO-19 V6.15 configuration: **Orange Pachycephalosaurus**, item **Jacket**. Its integrated historical image contains an orange domed-headed, spotted dinosaur.
- Registered standalone `assets/print-masters/dino/19.webp` has valid registry SHA256 `efa622b648677eefca329bd6cfa317c84b8b6bbea5f9a5b7f272176875499292`, but its actual visual is a **green/turquoise armored Ankylosaurus with yellow spikes** — NOT orange Pachycephalosaurus.
- The attempted comparison proof `dino19_3d_master_compact_v615.py` successfully rendered [workflow 46468456009](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46468456009) and QR tests passed, but the **illustration identity failed human visual audit**. That output is **REJECTED FOR DINO-19** despite automated QR passes.
- Do NOT substitute DINO-19 using the current `assets/print-masters/dino/19.webp` or mark the result approved. The historical Orange Pachycephalosaurus proof remains the current source-identity-correct candidate, though its cutter geometry has 7 alpha islands and is not production approved.
- The registered 3D folder includes other images with domed-headed dinosaurs, but none was verified to be the exact approved Orange Pachycephalosaurus master. Do not silently remap another ID or regenerate replacement art.

## Required source gate for next Dino artwork

1. Locate standalone 3D candidate in the user-approved Dinosaur master collection.
2. Match **illustration character, color, species and scene** to the design's approved identity, not merely same-number file or SHA.
3. Only after identity verification, SHA-lock source binary and compose with the existing user-approved V6.15 compact information panel (name/item/QR/star/footer).
4. Generate actual 97mm A4 proof, inspect possible subject clipping and die-cut contour, validate long/short/blank names, and decode SAMPLE QR directly from PDF.
5. User must visually approve each candidate; no commercial print approval implied. Real allocated QR, editable print layers, vendor-cut geometry, physical sample print and dispatch remain BLOCKED.

**DINO-19 status: NEEDS CORRECT 3D MASTER MAPPING / VISUAL APPROVAL PENDING / NOT FOR DISPATCH.** No checkout, production or main branch changes.
