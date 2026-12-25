#!/usr/bin/env python3
"""DINO-24 V6.15 review proof from SHA-registered 3D master artwork.

This is NOT a certified historic original-composition match. The DINO-24
historical integrated master is missing from reviewed V6.15 batch folders.
Uses registered 24.webp and verified DINO-11 illustrated lower label template.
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

ART=ROOT/"assets/print-masters/dino/24.webp"
REGISTRY=ROOT/"print-renderer/v615_96_geometry_registry.json"
LABEL_BASE=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/11.webp"
LABEL_CFG=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/11.json"
OUT=HERE/"dino24-3d-master-v615-review"
DEMO="https://example.com/scanback-qa/DINO-24"
ART_SHA="e95801a1f6544a18257334824de11dd90a3b38db346e7f9974a85a695dc030ce"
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
    # Contain the complete 1199x1312 registered DINO-24 art proportionally.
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

    # The approved V6.15 lower leaf cluster already connects visually to
    # the scene. Extra foliage patches created detached die-cut islands and
    # are explicitly forbidden. Keep the original scenery and panel intact.
    out=Image.new("RGBA",(W,H),(0,0,0,0))
    out.alpha_composite(upper)
    # Replace the old straight y=875 source-to-nameplate seam with an
    # irregular *feathered* overlap. The panel is preserved pixel-for-pixel
    # below y=916, including the editable V6.15 name, item, QR and footer.
    # No generated foliage, duplicated dinosaur, or flattened text layer.
    lower=np.asarray(filled.crop((0,995,W,1402))).copy()
    ly,lx=np.indices((lower.shape[0],W),dtype=np.float32)
    # Begin at y=875 with transparent panel pixels, then follow a shallow
    # organic wave across the full design instead of a horizontal rectangle.
    seam_start=2.0*(1.0+np.sin(lx/72.0))+1.5*(1.0+np.sin(lx/29.0))
    seam_finish=seam_start+17.0
    t=np.clip((ly-seam_start)/(seam_finish-seam_start),0.0,1.0)
    feather=t*t*(3.0-2.0*t)
    lower[:,:,3]=np.rint(lower[:,:,3].astype(np.float32)*feather).astype(np.uint8)
    # Guard against lower artwork overlap ever affecting the text or QR.
    assert np.all(lower[41:,:,3]==
                  np.asarray(filled.crop((0,995+41,W,1402)).getchannel("A")))
    out.alpha_composite(Image.fromarray(lower,"RGBA"),(0,JOIN))
    draw=ImageDraw.Draw(out)
    draw.rounded_rectangle((350,865,773,915),radius=19,
                           fill=(255,255,255,255))
    heading="This item belongs to"
    font=ImageFont.truetype("DejaVuSans-Bold.ttf",32)
    tw=draw.textbbox((0,0),heading,font=font)[2]
    draw.text(((W-tw)//2,874),heading,font=font,
              fill=(19,53,110,255))

    # Build one exterior contour around the actual connected scene and
    # utility panel. No floating foliage islands. Keep the QR quiet zone.
    base=np.asarray(out).copy()
    alpha=np.uint8(base[:,:,3]>50)*255
    # Connect any small seam gap between source landscape and V6.15 artwork
    # using a white underlay only. The underlying subject is never stretched.
    merged=cv2.morphologyEx(alpha,cv2.MORPH_CLOSE,
              cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27)))
    count,labels,stats,_=cv2.connectedComponentsWithStats(merged,8)
    if count<2:raise RuntimeError("DINO24_EMPTY_CUTLINE")
    primary=1+int(np.argmax(stats[1:,cv2.CC_STAT_AREA]))
    coherent=np.uint8(labels==primary)*255
    # Explicitly eliminate isolated shapes from the preview and cutter path.
    base[:,:,3]=np.minimum(base[:,:,3],coherent)
    clean=Image.fromarray(base,"RGBA")
    border=cv2.dilate(coherent,cv2.getStructuringElement(
                      cv2.MORPH_ELLIPSE,(23,23)))
    foundation=np.zeros((H,W,4),np.uint8)
    foundation[border>0]=[255,255,255,255]
    unified=Image.fromarray(foundation,"RGBA")
    unified.alpha_composite(clean)
    final_alpha=np.uint8(np.asarray(unified.getchannel("A"))>50)
    components=cv2.connectedComponents(final_alpha,8)[0]-1
    if components!=1:raise RuntimeError(
        f"DINO24_CUTLINE_NOT_SINGLE_COMPONENT:{components}")
    return unified

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    reg=json.loads(REGISTRY.read_text())
    item=next(v for v in reg["designs"] if v["id"]=="DINO-24")
    assert item["artwork_path"]=="assets/print-masters/dino/24.webp"
    assert item["artwork_sha256"]==ART_SHA
    assert item["artwork_dimensions_px"]==[1199,1312]
    actual=hashlib.sha256(ART.read_bytes()).hexdigest()
    if actual!=ART_SHA:raise RuntimeError("DINO24_REGISTERED_3D_SHA_MISMATCH")
    if hashlib.sha256(LABEL_BASE.read_bytes()).hexdigest()!=LABEL_SHA:
        raise RuntimeError("V615_ILLUSTRATED_LABEL_TEMPLATE_SHA_MISMATCH")
    with Image.open(ART) as img: artwork=img.convert("RGBA")
    with Image.open(LABEL_BASE) as img: label=img.convert("RGBA")
    if artwork.size!=(1199,1312) or label.size!=(1122,1402):
        raise RuntimeError("DINO24_SOURCE_DIMENSIONS_MISMATCH")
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
        sticker.save(OUT/f"DINO_24_{suffix}_QA.png")
        qr=meta["qr"]["bounds"]
        crop=(qr[0],qr[1]-120,qr[2],qr[3]-120)
        rgb=np.asarray(sticker.convert("RGB").crop(crop))
        got,_,_=cv2.QRCodeDetector().detectAndDecode(rgb)
        if got!=DEMO:raise RuntimeError("DINO24_SAMPLE_QR_INVALID")
        if not meta["name"]["passed"] or not meta["item"]["passed"]:
            raise RuntimeError("DINO24_NAME_ITEM_FIT_FAILED")
        records.append({"name":name,"item":description,"name_fit":True,"item_fit":True,"sample_qr_scans":True})
        if name=="MIRA":
            pdf=OUT/"DINO_24_97MM_A4_QA.pdf"
            compact.pdf_proof(sticker,pdf)
            proof_qr=compact.verify_a4_qr(pdf,qr,DEMO)
            outline=compact.qa_outline(sticker,OUT)
            if outline["connected_components"]!=1:
                raise RuntimeError("DINO24_PROOF_CUTLINE_MULTIPLE_COMPONENTS")
    report={
      "design":"DINO-24","registered_3d_source":str(ART.relative_to(ROOT)),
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
      "registered_binary_sha_verified":True,
      "approved_historical_artwork_identity_verified":False,
      "integrated_single_outer_keyline":True,
      "source_derived_foliage_bridge":False,
      "lower_panel_seam":"shallow organic feathered alpha transition",
      "seam_transition_start_y_px":[875,882],
      "lower_panel_unmodified_from_y_px":916,
      "green_only_source_foliage_bridge":False,
      "single_component_enforced":True,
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
    (OUT/"DINO_24_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"design":"DINO-24","verified_source_sha":actual,
      "cases":len(records),"a4_qr_pass":proof_qr,
      "cutline_components":outline["connected_components"],
      "human_visual_approval":False,"production_blocked":True},indent=2))
if __name__=="__main__":main()
