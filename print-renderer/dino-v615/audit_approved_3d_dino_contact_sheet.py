#!/usr/bin/env python3
"""Visually audit registered 3D Dinosaur candidates against approved identities."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
src=ROOT/"assets/print-masters/dino"
out=ROOT/"print-renderer/dino-v615/dino-3d-master-identity-audit"
out.mkdir(parents=True,exist_ok=True)
cols=4;rows=6;tw=260;th=250
sheet=Image.new("RGB",(cols*tw,rows*th),"#eef0f4")
draw=ImageDraw.Draw(sheet)
records=[]
for i in range(1,25):
    path=src/f"{i:02}.webp"
    img=Image.open(path).convert("RGB")
    thumb=img.copy();thumb.thumbnail((244,210))
    x=((i-1)%cols)*tw+(tw-thumb.width)//2
    y=((i-1)//cols)*th+8
    sheet.paste(thumb,(x,y))
    draw.text((((i-1)%cols)*tw+9,((i-1)//cols)*th+218),f"DINO {i:02}",fill="#17345b")
    records.append({"id":f"DINO-{i:02}","file":str(path.relative_to(ROOT)),
      "sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"size":list(img.size)})
sheet.save(out/"REGISTERED_3D_DINO_01_24_CONTACT_SHEET.jpg",quality=90)
(out/"REGISTERED_3D_DINO_IDENTITY_AUDIT.json").write_text(json.dumps(records,indent=2))
print("Contact sheet generated",len(records))
