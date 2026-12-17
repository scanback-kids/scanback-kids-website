#!/usr/bin/env python3
"""Fail-closed, SHA-audited archive of source art; not commercial print masters."""
import csv,hashlib,io,json,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/"qa-output"/"visual-archives";OUT.mkdir(parents=True,exist_ok=True)
sports=json.loads((ROOT/"print-renderer/sports-v615/sports_sha256_manifest.json").read_text())["files"]
dino=json.loads((ROOT/"print-renderer/v615_96_geometry_registry.json").read_text())["designs"]
dino=[r for r in dino if r["id"].startswith("DINO-")]
assert len(sports)==len(dino)==24
def package(kind, rows):
    dest=OUT/f"ScanBack_{kind}_24_Artwork_Archive_REVIEW_ONLY.zip"
    memo=[]
    with zipfile.ZipFile(dest,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for r in rows:
            idx=int(r["id"].split("-")[1]); tag=f"{idx:02d}"
            if kind=="Sports":
                p=ROOT/"print-renderer/sports-v615"/r["file"]
                name=f"SPORTS-{tag}.png";expected=r["sha256"]
                label="user-approved concept PNG; final layout/print not certified"
            else:
                p=ROOT/r["artwork_path"]
                name=f"DINO-{tag}.webp";expected=r["artwork_sha256"]
                label="SHA-registered standalone 3D source; complete user-approved sticker composite NOT implied"
            assert p.is_file(),f"missing: {p}"
            content=p.read_bytes()
            got=hashlib.sha256(content).hexdigest()
            assert got==expected,f"{r['id']} mismatch: {got}"
            z.writestr(name,content)
            memo.append({"id":r["id"],"filename":name,"sha256":got,"bytes":len(content),"evidence":label,
                         "historical_identity_exception":kind=="Dino" and idx in (19,20)})
        z.writestr("MANIFEST.json",json.dumps({"collection":kind,"count":24,
            "archive_type":"source artwork, NOT 24 final commercial V6.15 sticker composites",
            "commercial_print_approved":False,"paid_checkout_enabled":False,
            "dispatch_allowed":False,"sample_qr_only":True,"files":memo},indent=2))
        z.writestr("READ_ME_FIRST.txt",(
            "ScanBack Kids - REVIEW ONLY - NOT FOR PRINT OR DISPATCH\n"
            "This is 24 SHA-verified source ARTWORK files, not 24 independently certified final sticker proofs.\n"
            "Sports: 24 user-approved concept PNGs (verified against GitHub SHA manifest).\n"
            "Dino: 24 registered standalone 3D WebPs; some mappings differ from historic V6.15 titles,\n"
            "including DINO-19 and DINO-20. User approved recent visuals, but original-composite\n"
            "identity and physical cutter approval are not certified.\n"
            "No real customer QR, production authorization, shipping or checkout is included.\n"))
    return {"archive":str(dest.relative_to(ROOT)),"count":len(memo),"size":dest.stat().st_size}
results=[package("Sports",sports),package("Dino",dino)]
(OUT/"COLLECTION_REPORT.json").write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2))
