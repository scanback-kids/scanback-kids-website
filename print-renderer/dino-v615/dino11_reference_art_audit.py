#!/usr/bin/env python3
"""Compare DINO-11 catalog art to V6.15 approved integrated master (QA only)."""
from pathlib import Path
from PIL import Image
import json, hashlib
ROOT=Path(__file__).resolve().parents[2]
OUTPUT=ROOT/"print-renderer/dino-v615/dino11-reference-audit"
OUTPUT.mkdir(parents=True,exist_ok=True)
legacy=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/11.webp"
catalog=ROOT/"assets/print-masters/dino/11.webp"
config=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/11.json"
cfg=json.loads(config.read_text())
with Image.open(legacy) as m:
    m.convert("RGBA").save(OUTPUT/"DINO_11_APPROVED_V615_MASTER_REFERENCE.png")
    sz=list(m.size)
with Image.open(catalog) as m:
    m.convert("RGB").save(OUTPUT/"DINO_11_CURRENT_REGISTRY_ARTWORK.png")
    srcsz=list(m.size)
report={"catalog_id":"DINO-11","approved_config_title":cfg["title"],
        "approved_config_source":cfg["source"],
        "approved_v615_master":str(legacy.relative_to(ROOT)),
        "approved_v615_master_sha256":hashlib.sha256(legacy.read_bytes()).hexdigest(),
        "approved_v615_master_size":sz,
        "registered_catalog_art":str(catalog.relative_to(ROOT)),
        "registered_catalog_art_sha256":hashlib.sha256(catalog.read_bytes()).hexdigest(),
        "registered_catalog_art_size":srcsz,
        "same_binary":legacy.read_bytes()==catalog.read_bytes(),
        "source_identity_conflict_requires_review":True,
        "production_printing_allowed":False,"dispatch_allowed":False}
(OUTPUT/"DINO_11_REFERENCE_AUDIT.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
