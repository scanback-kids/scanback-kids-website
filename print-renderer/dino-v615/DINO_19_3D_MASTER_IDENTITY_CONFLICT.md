# DINO-19 source identity conflict — review branch only

## User instruction
User requested: "take the visual image from aproved 3d master folder of dino."

## Repository evidence
- Artwork folder available: `assets/print-masters/dino/`, with files `01.webp` through `24.webp`. No separate `assets/approved-3d-masters/dino/` directory exists on the review branch.
- Registry `print-renderer/v615_96_geometry_registry.json` maps DINO-19 to `assets/print-masters/dino/19.webp`, SHA256 `efa622b648677eefca329bd6cfa317c84b8b6bbea5f9a5b7f272176875499292`, 1448x1086.
- Historical original V6.15 config `print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/19.json` calls design 19 **Orange Pachycephalosaurus**, original source `dinosaur_jungle_adventure_sticker_label.png`.
- The new registered 3D master-based proof visibly shows a **green/teal spike-covered Ankylosaurus-like dinosaur**. It does **not** visually match the historical Orange Pachycephalosaurus identity; the file numbering/mapping needs review.
- New isolated candidate renderer: `print-renderer/dino-v615/dino19_3d_master_compact_v615.py`. It locks registered 3D source SHA, retains the established illustrated V6.15 lower label and SAMPLE QR layout, and produces candidate-only artifacts.
- GitHub Actions [run 46468456009](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46468456009): success, four label/QR tests and A4 PDF sample QR test passed.

## Decision and blockers
**DINO-19 artwork identity BLOCKED.** Do not label the green file as the accepted DINO-19 original, do not overwrite the approved historical Orange Pachycephalosaurus composition, and do not record user visual approval without explicit resolution. The proof is for comparing artwork sources only. It does not repair historic exact-match geometry.

DINO-19 previous orange V6.15 compact candidate stays intact; pending user visual decision and correct mapping. Commercial print, customer QR allocation, paid checkout and dispatch remain blocked. The provisional cutter path remains unapproved, with previous DINO-19 component-count concerns outstanding.
