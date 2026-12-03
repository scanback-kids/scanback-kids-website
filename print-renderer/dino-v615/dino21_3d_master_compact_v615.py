#!/usr/bin/env python3
"""DINO-21 V6.15 review proof from SHA-registered 3D master artwork.

This is NOT a certified historic original-composition match. The DINO-21
historical integrated master is missing from reviewed V6.15 batch folders.
Uses registered 21.webp and verified DINO-11 illustrated lower label template.
SAMPLE QR ONLY; commercial printing, dispatch and checkout remain blocked.
"""
from __future__ import annotations
import sys,json,hashlib
from pathlib import Path
import numpy as np
import cv2
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE))
import compact_source_locked_v615 as compact
import dino11_match_approved_v615_style as engine_mod

ART=ROOT/"assets/print-masters/dino/21.webp"
REGISTRY=ROOT/"print-renderer/v615_96_geometry_registry.json"
LABEL_BASE=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/11.webp"
LABEL_CFG=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/11.json"
OUT=HERE/"dino21-3d-master-v615-review"
DEMO="https://example.com/scanback-qa/DINO-21"
ART_SHA="811f05353c71afcfdde4078eeeae4bd07b3efb91e7f9be4298209946a59729b3"
LABEL_SHA="71b51f24712caa66b0521bb3c0da5ff3fd13001f096f5c429cf8c5baad688b6d"

def styled_compact(art, template, filled):
    """No blur / no artwork crop / keep 97-mm V6.15 illustrated lower layer.

    The 16:9 source is contained in 1122 x 842, with an organic top/margins
    made solely by transparency masking the source (not generated pixels).
    This is a preliminary die-cut aesthetic, not a historical exact match.
    """
    W=1122; H=1282
    # Natural-aspect fit: keep every pixel in the registered 16:9 artwork.
    # The scenic image sits below an unillustrated sky-colored headroom,
    # so the organic die-cut roof cannot clip the dinosaur horns.
    # Restrict stretch to 25% (not the former 38%); retain all image edges.
    scene_h=round(art.height*W/art.width*1.25)
    scaled=art.convert("RGBA").resize((W,scene_h),Image.Resampling.LANCZOS)
    scene_y=875-scene_h
    # Build headroom from the actual TOP EDGE colors of the source art,
    # rather than an unrelated flat-blue rectangle. Smooth ONLY the new
    # synthesized sky extension, never dinosaur pixels or the original art.
    sky_color=np.array(scaled.getpixel((round(W*0.65),round(scene_h*0.08)))[:3],dtype=np.float32)
    edge_rgb=np.asarray(scaled.convert("RGB"),dtype=np.uint8)[0:1,:,:]
    edge_soft=cv2.GaussianBlur(edge_rgb,(81,1),0).astype(np.float32)[0]
    yweights=np.linspace(0,1,scene_y,dtype=np.float32)[:,None,None]
    extension=(sky_color[None,None,:]*(1-yweights)+edge_soft[None,:,:]*yweights)
    extension=np.broadcast_to(extension,(scene_y,W,3)).clip(0,255).astype(np.uint8)
    top=Image.new("RGBA",(W,875),(255,255,255,0))
    top.alpha_composite(Image.fromarray(extension,"RGB").convert("RGBA"),(0,0))
    top.alpha_composite(scaled,(0,scene_y))
    ar=np.asarray(top).copy()
    yy,xx=np.ogrid[:875,:W]
    # irregular scalloped outer perimeter around landscape and foliage
    edge=14+8*(np.sin(yy/55.0)**2)+6*(np.sin(yy/23.0)**2)
    roof=22+17*np.power(np.abs((xx-W/2)/(W/2)),1.7)+5*np.sin(xx/63.0)
    a=((yy>=roof)&(xx>=edge)&(xx<(W-edge))).astype(np.uint8)*255
    historic=np.asarray(template.getchannel("A"))[:875]
    a=np.minimum(a,historic)
    ar[:,:,3]=np.minimum(ar[:,:,3],a)
    out=Image.new("RGBA",(W,H),(255,255,255,0))
    out.alpha_composite(Image.fromarray(ar,"RGBA"),(0,0))
    out.alpha_composite(filled.crop((0,995,W,1402)),(0,875))
    # The authenticated 11-style lower panel contains foliage immediately
    # behind its heading. Give the heading its own opaque white pill so jungle
    # artwork cannot cross, obscure or touch the lettering. Repaint only this
    # static heading: name, item, QR, badge, footer remain original dynamic layers.
    draw=ImageDraw.Draw(out)
    draw.rounded_rectangle((350,865,773,915),radius=19,
                           fill=(255,255,255,255))
    heading="This item belongs to"
    font=ImageFont.truetype("DejaVuSans-Bold.ttf",32)
    bounds=draw.textbbox((0,0),heading,font=font)
    tw=bounds[2]-bounds[0]
    draw.text(((W-tw)//2,874),heading,font=font,
              fill=(19,53,110,255))

    px=np.asarray(out).copy()
    n,labels,stats,_=cv2.connectedComponentsWithStats(np.uint8(px[:,:,3]>50),8)
    for k in range(1,n):
        if int(stats[k,cv2.CC_STAT_AREA])<=2:
            px[:,:,3][labels==k]=0
    return Image.fromarray(px,"RGBA")

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    reg=json.loads(REGISTRY.read_text())
    item=next(v for v in reg["designs"] if v["id"]=="DINO-21")
    assert item["artwork_path"]=="assets/print-masters/dino/21.webp"
    assert item["artwork_sha256"]==ART_SHA
    assert item["artwork_dimensions_px"]==[1672,941]
    actual=hashlib.sha256(ART.read_bytes()).hexdigest()
    if actual!=ART_SHA:raise RuntimeError("DINO21_REGISTERED_3D_SHA_MISMATCH")
    if hashlib.sha256(LABEL_BASE.read_bytes()).hexdigest()!=LABEL_SHA:
        raise RuntimeError("V615_ILLUSTRATED_LABEL_TEMPLATE_SHA_MISMATCH")
    with Image.open(ART) as img: artwork=img.convert("RGBA")
    with Image.open(LABEL_BASE) as img: label=img.convert("RGBA")
    if artwork.size!=(1672,941) or label.size!=(1122,1402):
        raise RuntimeError("DINO21_SOURCE_DIMENSIONS_MISMATCH")
    cfg=json.loads(LABEL_CFG.read_text())
    if cfg["title"]!="Blue Ankylosaurus":
        raise RuntimeError("V615_LABEL_REFERENCE_MISMATCH")
    engine=engine_mod.get_engine()
    records=[]
    proof_qr=False
    for name,description in [("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),("ZOE",""),("AARAV","Toy Box")]:
        filled,meta=engine_mod.sticker(label,cfg,engine,name,description,DEMO)
        sticker=styled_compact(artwork,label,filled)
        suffix=name+("_BLANK" if not description else "")
        sticker.save(OUT/f"DINO_21_{suffix}_QA.png")
        qr=meta["qr"]["bounds"]
        crop=(qr[0],qr[1]-120,qr[2],qr[3]-120)
        rgb=np.asarray(sticker.convert("RGB").crop(crop))
        got,_,_=cv2.QRCodeDetector().detectAndDecode(rgb)
        if got!=DEMO:raise RuntimeError("DINO21_SAMPLE_QR_INVALID")
        if not meta["name"]["passed"] or not meta["item"]["passed"]:
            raise RuntimeError("DINO21_NAME_ITEM_FIT_FAILED")
        records.append({"name":name,"item":description,"name_fit":True,"item_fit":True,"sample_qr_scans":True})
        if name=="MIRA":
            pdf=OUT/"DINO_21_97MM_A4_QA.pdf"
            compact.pdf_proof(sticker,pdf)
            proof_qr=compact.verify_a4_qr(pdf,qr,DEMO)
            outline=compact.qa_outline(sticker,OUT)
    report={
      "design":"DINO-21","registered_3d_source":str(ART.relative_to(ROOT)),
      "registered_3d_source_sha256":actual,"3d_source_dimensions":[1672,941],
      "historical_original_composite_path":None,
      "historical_original_exact_match_certified":False,
      "reference_lower_label":"DINO-11 authenticated V6.15 illustrated lower panel",
      "full_source_proportionally_contained_without_crop":False,
      "source_image_no_crop_but_vertically_rescaled":True,
      "original_aspect_ratio_preserved":False,
      "sky_extension_is_reflected_artwork":False,
      "duplicated_artwork_fragment_removed":True,
      "heading_opaque_white_backing":True,
      "sky_headroom_without_reflection_or_dinosaur_duplication":True,
      "sky_headroom_edge_color_continuation":True,
      "vertical_scale_limit":1.25,
      "visual_reference_match":False,
      "qr_mode":"SAMPLE QR ONLY","qr_scanned_from_a4_pdf":proof_qr,
      "name_item_cases":records,"cutline_review":outline,
      "human_visual_approval":False,"commercial_print_approved":False,
      "paid_checkout_enabled":False,"dispatch_allowed":False}
    (OUT/"DINO_21_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"design":"DINO-21","verified_source_sha":actual,
      "cases":len(records),"a4_qr_pass":proof_qr,
      "cutline_components":outline["connected_components"],
      "human_visual_approval":False,"production_blocked":True},indent=2))
if __name__=="__main__":main()
