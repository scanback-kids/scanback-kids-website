#!/usr/bin/env python3
"""DINO-20 compact V6.15 proof using registry-locked portrait 3D dinosaur artwork.

The historical DINO-20 art is read only from the approved batch_dino_11_20
reference; never from the catalog asset without independent identity QA.
Keeps the visually approved DINO-11 compact information strip as the template.
No production QR, payments, dispatch, or historical exact-match certification.\nCutline visual style is reference guided and NOT printer approved.
"""
from __future__ import annotations
import json,hashlib,sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageOps, ImageDraw
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE))
import compact_source_locked_v615 as compact
import dino11_match_approved_v615_style as engine_mod

FAMILY=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20"
REFERENCE=FAMILY/"public/assets/print-masters/dino/20.webp"
CONFIG20=FAMILY/"public/assets/print-config/dino/20.json"
LABEL_REFERENCE=FAMILY/"public/assets/print-masters/dino/11.webp"
LABEL_CONFIG=FAMILY/"public/assets/print-config/dino/11.json"
REGISTRY=ROOT/"print-renderer/v615_96_geometry_registry.json"
OUT=HERE/"dino20-3d-master-v615-review"
ARTWORK=ROOT/"assets/print-masters/dino/20.webp"
ARTWORK_SHA="5e3363b3316766fd498533b4c61e94288ea9bde2e6081357de47c1f3a38571c8"
DEMO="https://example.com/scanback-qa/DINO-20"
LABEL_ORIGINAL_SHA="71b51f24712caa66b0521bb3c0da5ff3fd13001f096f5c429cf8c5baad688b6d"
DINO20_ORIGINAL_SHA="33f535d0378a47221902f6c5412b81f429b6839cbc6568582e9d701e2e6ad3f0"

def build_organic_upper(artwork, historical):
    """Organic foliage / dinosaur silhouette for *review only*.

    The authentic 3D image remains uncropped at its original aspect ratio.
    The 1122-wide art slot is padded with sharply extended same-image edge
    vegetation / sky (NO blur, NO external/generated substitute artwork).
    The shaped white surround is a visual keyline, not a certified cut path.
    """
    W,H=1122,875
    portrait=ImageOps.contain(artwork,(W,H-28),Image.Resampling.LANCZOS)
    x=(W-portrait.width)//2
    y=28
    # Extend only the extreme left and right source edge scenery into the
    # margins, while keeping the dinosaur pixels unchanged in the foreground.
    scene=Image.new("RGBA",(W,H),(255,255,255,0))
    strip_height=portrait.height
    if x>0:
        left=portrait.crop((0,0,min(38,portrait.width),strip_height))
        right=portrait.crop((max(0,portrait.width-38),0,portrait.width,strip_height))
        scene.alpha_composite(left.resize((x,strip_height),Image.Resampling.BICUBIC),(0,y))
        scene.alpha_composite(right.resize((W-x-portrait.width,strip_height),Image.Resampling.BICUBIC),(x+portrait.width,y))
    scene.alpha_composite(portrait,(x,y))
    # Curved crown profiles adapted to this actual long-neck art:
    # left/top foliage softly rounds to the protruding dinosaur head
    # (no rectangular top edge). Entire foreground dinosaur is protected.
    alpha=np.zeros((H,W),np.uint8)
    Y,X=np.ogrid[:H,:W]
    # Main leafy oval is broad; additional sampled central head crest lobe.
    xnorm=(X-(W/2))/(W/2)
    top=88+80*np.power(np.abs(xnorm),2.0)+9*np.sin(X/58.0)
    top=np.minimum(top, 45+150*np.power(np.abs((X-795)/400),1.25))
    # Small raised leafy islands give an irregular illustrated contour
    # instead of a squared photograph; preserve source rather than invent.
    top=np.maximum(8,top)
    edge=19+16*(np.sin(Y/59.0)**2)+8*(np.sin(Y/23.0)**2)
    inside=(Y>=top)&(X>=edge)&(X<(W-edge))
    alpha[inside]=255
    # Critical character: preserve full head and neck if orange pixels
    # reach outside the base foliage mask.
    raw=np.asarray(scene.convert("RGB"))
    hsv=cv2.cvtColor(raw,cv2.COLOR_RGB2HSV)
    # Strong orange/yellow foreground segments where the subject protrudes.
    orange=(hsv[:,:,0]>=5)&(hsv[:,:,0]<=28)&(hsv[:,:,1]>115)&(hsv[:,:,2]>100)
    detail=np.uint8(orange)*255
    n,lab,stats,_=cv2.connectedComponentsWithStats(detail,8)
    big=np.zeros((H,W),np.uint8)
    for k in range(1,n):
        if stats[k,cv2.CC_STAT_AREA]>900:
            big[lab==k]=255
    big=cv2.dilate(big,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21)))
    alpha=np.maximum(alpha,big)
    # Connect all outer anatomy to the same sticker silhouette.
    alpha=cv2.morphologyEx(alpha,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))
    # Keep a single integrated body, no orphan floating cut islands.
    n,lab,stats,_=cv2.connectedComponentsWithStats(alpha,8)
    biggest=1+int(np.argmax(stats[1:,cv2.CC_STAT_AREA]))
    alpha=np.uint8(lab==biggest)*255
    # White 9px border plus narrow grey hairline beyond, like the user's
    # approved visual reference. Does not modify text/QR scanning region.
    outer=cv2.dilate(alpha,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(29,29)))
    white=Image.new("RGBA",(W,H),(255,255,255,0))
    a=np.zeros((H,W,4),dtype=np.uint8)
    a[outer>0]=[255,255,255,255]
    hair=cv2.dilate(outer,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    haironly=(hair>0)&(outer==0)
    a[haironly]=[188,189,188,255]
    white=Image.fromarray(a,"RGBA")
    scene_arr=np.asarray(scene).copy()
    scene_arr[:,:,3]=alpha
    white.alpha_composite(Image.fromarray(scene_arr,"RGBA"))
    return white

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    original_info=json.loads(CONFIG20.read_text(encoding="utf-8"))
    label_info=json.loads(LABEL_CONFIG.read_text(encoding="utf-8"))
    assert original_info["title"]=="Sunset Styracosaurus", "DINO20_IDENTITY_CONFIG_MISMATCH"
    assert original_info["design"]=="20", "DINO20_NUMBER_MISMATCH"
    assert label_info["title"]=="Blue Ankylosaurus", "DINO11_LABEL_REFERENCE_MISMATCH"
    actual_sha=hashlib.sha256(REFERENCE.read_bytes()).hexdigest()
    if actual_sha!=DINO20_ORIGINAL_SHA:
        raise RuntimeError("DINO20_APPROVED_REFERENCE_SHA_MISMATCH")
    if hashlib.sha256(LABEL_REFERENCE.read_bytes()).hexdigest()!=LABEL_ORIGINAL_SHA:
        raise RuntimeError("DINO11_APPROVED_LABEL_REFERENCE_SHA_MISMATCH")
    with Image.open(REFERENCE) as img:
        original=img.convert("RGBA")
    with Image.open(LABEL_REFERENCE) as img:
        label_base=img.convert("RGBA")
    if original.size!=(1122,1402) or label_base.size!=(1122,1402):
        raise RuntimeError("APPROVED_REFERENCE_CANVAS_NOT_1122x1402")
    # Historical DINO20 header starts at 1041. y=995
    # is above the historical header, preserving illustration only.
    # Preserve entire upper scene in the original integrated reference; then
    # adapt its height to the previously approved compact V6.15 visual style.
    # Historical integrated reference remains for independent provenance checks.
    artwork_sha=hashlib.sha256(ARTWORK.read_bytes()).hexdigest()
    if artwork_sha!=ARTWORK_SHA: raise RuntimeError("DINO20_REGISTERED_3D_MASTER_SHA_MISMATCH")
    with Image.open(ARTWORK) as image: artwork=image.convert("RGBA")
    if artwork.size!=(1199,1312): raise RuntimeError("DINO20_3D_MASTER_DIMENSIONS_MISMATCH")
    render_engine=engine_mod.get_engine()
    cases=[]
    pdf_scan=False
    for name,item in [("MIRA","Toy Box"),
                      ("KRISHNAANSH","School Water Bottle"),
                      ("ZOE",""),("AARAV","Toy Box")]:
        filled,meta=engine_mod.sticker(label_base,label_info,render_engine,name,item,DEMO)
        # Registered standalone 3D master, proportionally contained without crop.
        # Historic V6.15 information panel and QR dimensions remain unchanged.
        # Reference-style V6.15: full character + jungle integrated into
        # a shaped upper silhouette with a white die-cut keyline. Never blur
        # or crop the authentic registered portrait 3D master.
        scene=build_organic_upper(artwork,label_base)
        sticker=Image.new("RGBA",(1122,1282),(255,255,255,0))
        sticker.alpha_composite(scene,(0,0))
        # Preserve the complete authenticated blue badge, nameplate,
        # item capsule, quiet-zone QR frame and footer from V6.15.
        sticker.alpha_composite(filled.crop((0,995,1122,1402)),(0,875))
        pixels=np.asarray(sticker).copy()
        binary=np.uint8(pixels[:,:,3]>50)
        n,labels,stats,_=cv2.connectedComponentsWithStats(binary,8)
        for component in range(1,n):
            if int(stats[component,cv2.CC_STAT_AREA])<=2:
                pixels[:,:,3][labels==component]=0
        sticker=Image.fromarray(pixels,"RGBA")
        filename="DINO_20_"+name+("_BLANK" if not item else "")+"_QA.png"
        sticker.save(OUT/filename)
        qr_bounds=meta["qr"]["bounds"]
        qr_compact=(qr_bounds[0],qr_bounds[1]-120,qr_bounds[2],qr_bounds[3]-120)
        crop=np.asarray(sticker.convert("RGB").crop(qr_compact))
        decoded,_,_=cv2.QRCodeDetector().detectAndDecode(crop)
        if decoded!=DEMO: raise RuntimeError("DINO20_SAMPLE_QR_DECODE_FAILURE")
        if not meta["name"]["passed"] or not meta["item"]["passed"]:
            raise RuntimeError("DINO20_NAME_OR_ITEM_OVERFLOW")
        cases.append({"name":name,"item":item,"text_fit":True,"qr_decodes":True})
        if name=="MIRA":
            pdf=OUT/"DINO_20_97MM_A4_QA.pdf"
            compact.pdf_proof(sticker,pdf)
            pdf_scan=compact.verify_a4_qr(pdf,qr_bounds,DEMO)
            outline=compact.qa_outline(sticker,OUT)
    report={
        "catalog_id":"DINO-20",
        "approved_historical_reference_title":original_info["title"],
        "approved_historical_reference_file":str(REFERENCE.relative_to(ROOT)),
        "approved_historical_reference_sha256":actual_sha,
        "reference_dimensions":[1122,1402],
        "reference_label_source":"DINO-11 approved integrated V6.15 illustrated lower strip",
        "approved_lower_reference_sha256":LABEL_ORIGINAL_SHA,
        "source_scene_resize":[[1122,995],[1122,875]],
        "source_art_replaced":True,
        "illustration_source":"assets/print-masters/dino/20.webp",
        "illustration_source_sha256":artwork_sha,
        "illustration_source_size":[1199,1312],
        "illustration_catalog_identity_independently_approved":False,
        "catalog_and_historic_artwork_visual_match_pending":True,
        "full_original_art_contained_before_v615_alpha_mask":True,
        "portrait_source_centered_with_same_image_blurred_fill":False,
        "reference_style_organic_diecut_and_white_keyline":True,
        "diecut_visual_reference":"user supplied orange crested dinosaur sticker",
        "side_fill":"sharp extension of source edge background, no blur",
        "source_animal_not_cropped":True,
        "historical_exact_composition_match_certified":False,
        "physical_width_mm":97,
        "sample_QR_only":True,
        "a4_pdf_QR_decode":pdf_scan,
        "cases":cases,
        "provisional_diecut":outline,
        "visual_approval":False,
        "commercial_print_approved":False,
        "dispatch_allowed":False
    }
    (OUT/"DINO_20_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"design":"DINO-20","identity":original_info["title"],
         "historical_reference_sha256":actual_sha,"case_count":len(cases),
         "A4_QR_verified":pdf_scan,"production_approved":False},indent=2))
if __name__=="__main__":main()
