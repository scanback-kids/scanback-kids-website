#!/usr/bin/env python3
"""Contact sheet of existing registered 3D dinosaur source binaries, no substitutions."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import hashlib,json
root=Path(__file__).resolve().parents[2]
out=root/"print-renderer/dino-v615/dino-3d-identity-audit"
out.mkdir(parents=True,exist_ok=True)
reg=json.loads((root/"print-renderer/v615_96_geometry_registry.json").read_text())
ids=range(17,25)
w,h=460,380
sheet=Image.new("RGB",(4*w,2*h),"#eef1f5")
d=ImageDraw.Draw(sheet)
records=[]
for i,index in enumerate(ids):
    rec=next(r for r in reg["designs"] if r["id"]==f"DINO-{index:02d}")
    p=root/rec["artwork_path"]
    sha=hashlib.sha256(p.read_bytes()).hexdigest()
    if sha!=rec["artwork_sha256"]:
        raise RuntimeError(f"DINO-{index:02d}: registered source SHA changed")
    with Image.open(p) as img:
        art=ImageOps.contain(img.convert("RGB"),(438,328),Image.Resampling.LANCZOS)
    x=(i%4)*w;y=(i//4)*h
    sheet.paste(art,(x+(w-art.width)//2,y+6))
    d.text((x+14,y+341),f'DINO-{index:02d}  registered 3D art',fill="#1a2842")
    d.text((x+14,y+359),sha[:20],fill="#49566b")
    records.append({"id":rec["id"],"artwork":str(p.relative_to(root)),"sha256":sha,
                    "size":list(Image.open(p).size),
                    "artwork_registered":True,
                    "identity_approved_by_user_from_this_contact_sheet":False})
sheet.save(out/"DINO_17_24_3D_MASTER_IDENTITY_SHEET.png")
(out/"REGISTERED_3D_MASTER_AUDIT.json").write_text(json.dumps(records,indent=2))
print(json.dumps({"result":"PASS","count":len(records),"source_sha_valid":True,
                  "identity_visually_confirmed":False},indent=2))
