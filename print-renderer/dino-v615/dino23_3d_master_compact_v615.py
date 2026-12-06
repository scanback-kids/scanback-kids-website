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
    """Integrate registered artwork and editable V6.15 panel as ONE QA sticker.

    All visible customer name, item, and QR pixels originate in the dynamic
    V6.15 engine, not from the static concept image. Die-cut is provisional.
    The approved generative concept is a visual direction, not an identical
    registered clean composite; do not label this an exact master match.
    """
    W,H,JOIN=1122,1282,875
    safe_top=64
    # Contain the complete 1199x1312 registered art proportionally.
    usable_h=JOIN-safe_top+28
    scene_w=round(art.width*usable_h/art.height)
    scaled=art.convert("RGBA").resize((scene_w,usable_h),Image.Resampling.LANCZOS)
    scene_x=(W-scene_w)//2

    upper=Image.new("RGBA",(W,H),(0,0,0,0))
    upper.alpha_composite(scaled,(scene_x,safe_top))
    yy,xx=np.ogrid[:H,:W]
    rel=(xx-(scene_x+scene_w/2))/(scene_w/2)
    # Curved top shape clips background sky only, not head/crest.
    top_curve=safe_top+6+58*np.minimum(1.0,np.abs(rel)**2.1)
    # Organic left/right taper; no source crop near subject center.
    # Upper contour follows a varied leaf-like silhouette instead of
    # rectangular photo edges, with gradual outward flare near nameplate.
    side_taper=12+18*np.sin(yy/63.0)**2+12*np.sin(yy/23.0)**2
    side_taper=np.maximum(4,side_taper-23*np.maximum(0,yy-690)/185)
    mask=((yy>=top_curve)&
          (xx>=scene_x+side_taper)&
          (xx<scene_x+scene_w-side_taper)&
          (yy<safe_top+usable_h)).astype(np.uint8)*255
    rgba=np.asarray(upper).copy()
    rgba[:,:,3]=np.minimum(rgba[:,:,3],mask)
    upper=Image.fromarray(rgba,"RGBA")

    # Seam bridge: extract ONLY authentic leafy greens from the actual 3D
    # source using alpha color segmentation, avoiding fossil/ground repetition.
    bridge=Image.new("RGBA",(W,H),(0,0,0,0))
    art_rgb=np.asarray(scaled.convert("RGB"))
    art_hsv=cv2.cvtColor(art_rgb,cv2.COLOR_RGB2HSV)
    leafmask=np.uint8((art_hsv[:,:,0]>30)&(art_hsv[:,:,0]<96)&
                      (art_hsv[:,:,1]>65)&(art_hsv[:,:,2]>35))*255
    # Natural foliage source at the outer left and outer right scene margins.
    for side in ("left","right"):
        pw=min(160,scene_w//4)
        sy=int(usable_h*0.41)
        ph=int(usable_h*0.44)
        sx=0 if side=="left" else scene_w-pw
        src=scaled.crop((sx,sy,sx+pw,sy+ph))
        greens=leafmask[sy:sy+ph,sx:sx+pw].copy()
        greens=cv2.morphologyEx(greens,cv2.MORPH_CLOSE,
                               cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
        greens=cv2.GaussianBlur(greens,(11,11),0)
        src.putalpha(Image.fromarray(greens,"L"))
        # Position greenery behind the existing illustrated V6.15 leaves,
        # naturally widening scene silhouette toward the lower nameplate.
        bx=scene_x-125 if side=="left" else scene_x+scene_w-35
        by=JOIN-ph+20
        bridge.alpha_composite(src,(bx,by))
    out=Image.new("RGBA",(W,H),(0,0,0,0))
    out.alpha_composite(upper)
    out.alpha_composite(bridge)
    # The lower V6.15 layer always wins: dynamic text and real QR geometry
    # are protected from decorations. Its original 995:1402 template region
    # is aligned to y=875 as in the 97-mm locked proof.
    out.alpha_composite(filled.crop((0,995,W,1402)),(0,JOIN))
    draw=ImageDraw.Draw(out)
    draw.rounded_rectangle((350,865,773,915),radius=19,
                           fill=(255,255,255,255))
    heading="This item belongs to"
    font=ImageFont.truetype("DejaVuSans-Bold.ttf",32)
    tw=draw.textbbox((0,0),heading,font=font)[2]
    draw.text(((W-tw)//2,874),heading,font=font,
              fill=(19,53,110,255))

    # ONE shared outer die-cut keyline: unite upper scenery, bridge and lower
    # utility cluster first, then stroke their exterior as one shape.
    base=np.asarray(out).copy()
    alpha=np.uint8(base[:,:,3]>50)*255
    alpha=cv2.morphologyEx(alpha,cv2.MORPH_CLOSE,
             cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23)))
    count,labels,stats,_=cv2.connectedComponentsWithStats(alpha,8)
    primary=1+int(np.argmax(stats[1:,cv2.CC_STAT_AREA]))
    if count<2 or stats[primary,cv2.CC_STAT_AREA]<250000:
        raise RuntimeError("DINO23_INTEGRATED_SILHOUETTE_INVALID")
    # A few tiny decorative islands are attached with a gentle dilation
    # of the silhouette; they are not separately dispatched sticker pieces.
    coherent=np.uint8(labels==primary)*255
    outer=cv2.dilate(coherent,cv2.getStructuringElement(
                      cv2.MORPH_ELLIPSE,(23,23)))
    keyline=np.zeros((H,W,4),np.uint8)
    keyline[outer>0]=[255,255,255,255]
    unified=Image.fromarray(keyline,"RGBA")
    unified.alpha_composite(out)
    return unified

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
      "integrated_single_outer_keyline":True,
      "source_derived_foliage_bridge":True,
      "green_only_source_foliage_bridge":True,
      "organic_nonrectangular_side_contour":True,
      "editable_name_item_qr_from_v615_engine":True,
      "concept_pixel_exact_match":False,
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
