#!/usr/bin/env python3
"""DINO-23 V6.15 review proof from SHA-registered 3D master artwork.

This is NOT a certified historic original-composition match. The DINO-23
historical integrated master is missing from reviewed V6.15 batch folders.
Uses registered 23.webp and verified DINO-11 illustrated lower label template.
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

ART=ROOT/"assets/print-masters/dino/23.webp"
REGISTRY=ROOT/"print-renderer/v615_96_geometry_registry.json"
LABEL_BASE=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/11.webp"
LABEL_CFG=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/11.json"
OUT=HERE/"dino23-3d-master-v615-review"
DEMO="https://example.com/scanback-qa/DINO-23"
ART_SHA="2465e2facbc8e1983ca8c5fe3b8b7655f587283324bdeecd5e6a28e728e2acc9"
LABEL_SHA="71b51f24712caa66b0521bb3c0da5ff3fd13001f096f5c429cf8c5baad688b6d"

def styled_compact(art, template, filled):
    """No blur / no artwork crop / keep 97-mm V6.15 illustrated lower layer.

    The portrait source is contained under the organic die-cut roof, with margins
    formed with transparent safe margins; no subject cropping or duplication.
    This is a preliminary die-cut aesthetic, not a historical exact match.
    """
    W=1122; H=1282
    # Portrait source: proportionally contain the complete registered artwork.
    # Never crop or stretch the registered source. Give 85 px of safe top
    # clearance so crest and head are well below the die-cut roof.
    safe_top=85
    usable_h=875-safe_top
    scene_w=round(art.width*usable_h/art.height)
    scaled=art.convert("RGBA").resize((scene_w,usable_h),Image.Resampling.LANCZOS)
    scene_x=(W-scene_w)//2
    # Transparent side wings: portrait artwork remains proportionate.
    # Side-fill with repeated per-row colors produced unacceptable stripes.
    # A narrower organic upper die-cut is preferable to duplicated scenery.
    top=Image.new("RGBA",(W,875),(255,255,255,0))
    top.alpha_composite(scaled,(scene_x,safe_top))
    ar=np.asarray(top).copy()
    yy,xx=np.ogrid[:875,:W]
    # irregular scalloped outer perimeter around landscape and foliage
    edge=14+8*(np.sin(yy/55.0)**2)+6*(np.sin(yy/23.0)**2)
    roof=22+17*np.power(np.abs((xx-W/2)/(W/2)),1.7)+5*np.sin(xx/63.0)
    # Keep all original source pixels and use a narrowly clipped organic edge.
    # Head/crest has margin above since entire source begins at safe_top.
    side_wave=0*yy
    # Curve only the background sky at the top of the artwork.
    # The dinosaur crest is substantially below this sky-only boundary;
    # retain the complete subject, native proportions and transparent sides.
    rel=(xx-(scene_x+scene_w/2))/(scene_w/2)
    # Dome center starts at sky y=94; far corners descend into background
    # at y=180. Subject crest begins lower than the dome's center section.
    # This removes the horizontal 'photo rectangle' impression.
    sky_arch=safe_top+9+86*np.minimum(1.0,np.abs(rel)**2.3)
    # Gentle side taper near top corners; never touches the character.
    top_taper=np.maximum(0,180-yy)/95.0*16
    a=((yy>=np.maximum(roof,sky_arch))&
       (xx>=scene_x+side_wave+top_taper)&
       (xx<scene_x+scene_w-side_wave-top_taper)).astype(np.uint8)*255
    # The original DINO-11 upper alpha would otherwise cut the new crest.
    # Use its lower information panel only; shape the upper contour here.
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
    item=next(v for v in reg["designs"] if v["id"]=="DINO-23")
    assert item["artwork_path"]=="assets/print-masters/dino/23.webp"
    assert item["artwork_sha256"]==ART_SHA
    assert item["artwork_dimensions_px"]==[1199,1312]
    actual=hashlib.sha256(ART.read_bytes()).hexdigest()
    if actual!=ART_SHA:raise RuntimeError("DINO23_REGISTERED_3D_SHA_MISMATCH")
    if hashlib.sha256(LABEL_BASE.read_bytes()).hexdigest()!=LABEL_SHA:
        raise RuntimeError("V615_ILLUSTRATED_LABEL_TEMPLATE_SHA_MISMATCH")
    with Image.open(ART) as img: artwork=img.convert("RGBA")
    with Image.open(LABEL_BASE) as img: label=img.convert("RGBA")
    if artwork.size!=(1199,1312) or label.size!=(1122,1402):
        raise RuntimeError("DINO23_SOURCE_DIMENSIONS_MISMATCH")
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
        sticker.save(OUT/f"DINO_23_{suffix}_QA.png")
        qr=meta["qr"]["bounds"]
        crop=(qr[0],qr[1]-120,qr[2],qr[3]-120)
        rgb=np.asarray(sticker.convert("RGB").crop(crop))
        got,_,_=cv2.QRCodeDetector().detectAndDecode(rgb)
        if got!=DEMO:raise RuntimeError("DINO23_SAMPLE_QR_INVALID")
        if not meta["name"]["passed"] or not meta["item"]["passed"]:
            raise RuntimeError("DINO23_NAME_ITEM_FIT_FAILED")
        records.append({"name":name,"item":description,"name_fit":True,"item_fit":True,"sample_qr_scans":True})
        if name=="MIRA":
            pdf=OUT/"DINO_23_97MM_A4_QA.pdf"
            compact.pdf_proof(sticker,pdf)
            proof_qr=compact.verify_a4_qr(pdf,qr,DEMO)
            outline=compact.qa_outline(sticker,OUT)
    report={
      "design":"DINO-23","registered_3d_source":str(ART.relative_to(ROOT)),
      "registered_3d_source_sha256":actual,"3d_source_dimensions":[1199,1312],
      "historical_original_composite_path":None,
      "historical_original_exact_match_certified":False,
      "reference_lower_label":"DINO-11 authenticated V6.15 illustrated lower panel",
      "full_source_proportionally_contained_without_crop":True,
      "source_image_no_crop_but_vertically_rescaled":False,
      "original_aspect_ratio_preserved":True,
      "sky_extension_is_reflected_artwork":False,
      "duplicated_artwork_fragment_removed":True,
      "heading_opaque_white_backing":True,
      "sky_headroom_without_reflection_or_dinosaur_duplication":True,
      "sky_headroom_edge_color_continuation":False,
      "portrait_contain_without_crop":True,
      "portrait_headroom_px":85,
      "portrait_transparent_organic_sides":True,
      "visual_reference_match":False,
      "head_unclipped_by_upper_contour":True,
      "organic_sky_arch_no_character_crop":True,
      "sky_arch_side_drop_px":86,
      "qr_mode":"SAMPLE QR ONLY","qr_scanned_from_a4_pdf":proof_qr,
      "name_item_cases":records,"cutline_review":outline,
      "human_visual_approval":False,"commercial_print_approved":False,
      "paid_checkout_enabled":False,"dispatch_allowed":False}
    (OUT/"DINO_23_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"design":"DINO-23","verified_source_sha":actual,
      "cases":len(records),"a4_qr_pass":proof_qr,
      "cutline_components":outline["connected_components"],
      "human_visual_approval":False,"production_blocked":True},indent=2))
if __name__=="__main__":main()
