# ScanBack Kids V6.15 — DINO-01–10 legacy proof review (2026-11-27)

**Branch:** `review/v615-96-production-integration`  
**Source:** GitHub Actions run [46042219081](https://github.com/scanback-kids/scanback-kids-website/actions/runs/46042219081), artifact `DINO_01_10_original_V615_review_QA_ONLY`.  
**Scope:** visual review of the generated A4 PDF and source-to-legacy side-by-side image. QA only; not approval for production.

## Findings by design

| Catalog ID | Approved illustration | Historical integrated candidate | Review status |
|---|---|---|---|
| DINO-01 | Green T-Rex | None recovered | **BLOCKED — missing original composite** |
| DINO-02 | Purple Triceratops | `dino-purple` | **BLOCKED — similar subject, different pose/background/composition; not exact same illustration** |
| DINO-03 | Orange Stegosaurus | None recovered | **BLOCKED — missing original composite** |
| DINO-04 | Blue long-neck dinosaur | None recovered | **BLOCKED — missing original composite** |
| DINO-05 | Red flying Pterosaur | None recovered | **BLOCKED — missing original composite** |
| DINO-06 | Blue spiked dinosaur | None recovered | **BLOCKED — missing original composite** |
| DINO-07 | Pink baby dinosaur with eggs | `dino-07` | **VISUAL CANDIDATE — subject and scene recognizable; requires exact-source composition identity approval** |
| DINO-08 | Yellow sail-backed dinosaur in water | `dino-08` | **VISUAL CANDIDATE — subject and scene recognizable; requires exact-source composition identity approval** |
| DINO-09 | Turquoise baby dinosaur | `dino-09` | **VISUAL CANDIDATE — subject and scene recognizable; requires exact-source composition identity approval** |
| DINO-10 | Green, purple and orange dinosaur trio | `dino-10` | **VISUAL CANDIDATE — subject and scene recognizable; requires exact-source composition identity approval** |

## A4 source proof inspection

- The historical mixed-theme DINO-purple sticker uses an 82 mm prototype width; the DINO-07–10 legacy stickers use 95 mm prototype widths. **Do not identify this proof as the target 97 mm commercial proof.**
- Visible nameplates, separate yellow item-label panels, illustrated white QR zones and irregular printed sticker outlines are present in all five recovered historical candidates.
- The short test values `AARAV` / `Water Bottle` look centered and legible in the rendered A4 pages. **Long-name and blank-item cases still require proof review.**
- The QR blocks visibly sit inside separate white panels. The workflow **did not establish production QR allocation or final physical scan approval**.
- Light contour artwork in the historical raster composites is **not a verified vector cutting contour**. Bleed, supplier cut tolerance, and final 97 mm scaling remain blocked.
- The first A4 proof page has four stickers and the second contains one. These are the five *historical candidates*, **not ten restored catalog print masters**.

## Mandatory gates

1. Do not transfer DINO-02 legacy geometry or artwork to the approved DINO-02 purple Triceratops until a matching source-backed composition is recovered or an explicit new composition design is visually approved.
2. For DINO-07–10, compare the integrated source artwork at full resolution against the approved catalog artwork and document any changed pose/background. A matching dinosaur species and palette are insufficient to certify an exact composition.
3. Recover or individually design (for explicit approval) the integrated nameplate, item panel, QR panel, and contour for DINO-01 and DINO-03–06 without replacing the approved character identities.
4. Prove final 97 mm A4 output, text-fit edge cases, QR scan reliability, and vector die-cut geometry before marking any item print approved.
5. Production checkout, dispatch and the immutable registry remain unchanged.

**Conclusion:** 5 source-backed legacy candidates reviewed; four promising DINO-07–10 identity candidates; no final commercial print masters approved.
