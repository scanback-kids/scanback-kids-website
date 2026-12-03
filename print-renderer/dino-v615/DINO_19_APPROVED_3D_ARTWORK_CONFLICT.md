# DINO-19 approved-3D-folder artwork identity conflict

**Review branch only:** `review/v615-96-production-integration`. Keep commercial print and dispatch blocked.

The user requested that DINO-19 take its visual illustration from the approved 3D Dinosaur master folder rather than its historical integrated V6.15 composite.

### Verified source
- Folder/artwork: `assets/print-masters/dino/19.webp`.
- SHA-256 `efa622b648677eefca329bd6cfa317c84b8b6bbea5f9a5b7f272176875499292`, verified against `print-renderer/v615_96_geometry_registry.json`.
- Dimensions: 1448×1086; entire scene included proportionally and without cover-crop.
- **Visual content actually observed:** teal/green rounded Ankylosaurus-like dinosaur with many tan/gold spikes and a clubbed tail, in a jungle waterfall/volcano setting.
- **Original V6.15 historical identity:** `Orange Pachycephalosaurus`, from `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/19.json`; historical master depicts an orange dome-headed dinosaur, NOT the green gold-spiked one.
- The user has **not** approved this new green dinosaur as DINO-19. Both artwork-to-ID interpretations are kept intact pending a specific user selection.

### Development
- Separate review-only renderer `dino19_approved_3d_master_compact_v615.py`, no destructive overwrite of historical renderer.
- [GitHub Actions run 46468516789](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46468516789) successful. Label/name tests 4/4, PDF sample QR decodes, proposed contour one connected component (67 vector vertices), 1.5 mm outward nominal cut offset. The lower DINO-11 approved illustrated V6.15 nameplate, item, badge, QR and foliage retained.
- **Identity gate: BLOCKED** until user confirms whether the green spiked art should be assigned to DINO-19 or we must locate the intended Orange Pachycephalosaurus standalone master from the approved 3D library.
- Original historical full-height compact exact-match: NOT certified. Production QR: SAMPLE ONLY. Printer cutter geometry: NOT certified.
- Production printing, checkout and dispatch remain disabled.
