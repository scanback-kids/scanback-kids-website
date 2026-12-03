#!/usr/bin/env python3
"""DINO-12 compact V6.15 review based on ORIGINAL V6.15 Orange Crested Dinosaur.

The historical DINO-12 art is read only from the approved batch_dino_11_20
reference; never from the catalog asset without independent identity QA.
Keeps the visually approved DINO-11 compact information strip as the template.
No production QR, payments, dispatch, or historical exact-match certification.
"""
from __future__ import annotations
import json,hashlib,sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE))
import compact_source_locked_v615 as compact
import dino11_match_approved_v615_style as engine_mod

FAMILY=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20"
REFERENCE=FAMILY/"public/assets/print-masters/dino/12.webp"
CONFIG12=FAMILY/"public/assets/print-config/dino/12.json"
LABEL_REFERENCE=FAMILY/"public/assets/print-masters/dino/11.webp"
LABEL_CONFIG=FAMILY/"public/assets/print-config/dino/11.json"
REGISTRY=ROOT/"print-renderer/v615_96_geometry_registry.json"
OUT=HERE/"dino12-compact-v615-review"
DEMO="https://example.com/scanback-qa/DINO-12"
LABEL_ORIGINAL_SHA="71b51f24712caa66b0521bb3c0da5ff3fd13001f096f5c429cf8c5baad688b6d"
DINO12_ORIGINAL_SHA="187192ccb8d1f9bc2c8098305ad6f8846ae88af7ebc9e5e3d198133b756d39c3"

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    original_info=json.loads(CONFIG12.read_text(encoding="utf-8"))
    label_info=json.loads(LABEL_CONFIG.read_text(encoding="utf-8"))
    assert original_info["title"]=="Orange Crested Dinosaur", "DINO12_IDENTITY_CONFIG_MISMATCH"
    assert original_info["design"]=="12", "DINO12_NUMBER_MISMATCH"
    assert label_info["title"]=="Blue Ankylosaurus", "DINO11_LABEL_REFERENCE_MISMATCH"
    actual_sha=hashlib.sha256(REFERENCE.read_bytes()).hexdigest()
    if actual_sha!=DINO12_ORIGINAL_SHA:
        raise RuntimeError("DINO12_APPROVED_REFERENCE_SHA_MISMATCH")
    if hashlib.sha256(LABEL_REFERENCE.read_bytes()).hexdigest()!=LABEL_ORIGINAL_SHA:
        raise RuntimeError("DINO11_APPROVED_LABEL_REFERENCE_SHA_MISMATCH")
    with Image.open(REFERENCE) as img:
        original=img.convert("RGBA")
    with Image.open(LABEL_REFERENCE) as img:
        label_base=img.convert("RGBA")
    if original.size!=(1122,1402) or label_base.size!=(1122,1402):
        raise RuntimeError("APPROVED_REFERENCE_CANVAS_NOT_1122x1402")
    # Historical DINO12 label begins lower than DINO11 (+58px). y=995
    # is above the historical header at y=1075, preserving illustration only.
    # Preserve entire upper scene in the original integrated reference; then
    # adapt its height to the previously approved compact V6.15 visual style.
    upper=original.crop((0,0,1122,995)).resize((1122,875),Image.Resampling.LANCZOS)
    render_engine=engine_mod.get_engine()
    cases=[]
    pdf_scan=False
    for name,item in [("MIRA","Water Bottle"),
                      ("KRISHNAANSH","School Water Bottle"),
                      ("ZOE",""),("AARAV","Water Bottle")]:
        filled,meta=engine_mod.sticker(label_base,label_info,render_engine,name,item,DEMO)
        sticker=Image.new("RGBA",(1122,1282),(255,255,255,0))
        sticker.alpha_composite(upper,(0,0))
        sticker.alpha_composite(filled.crop((0,995,1122,1402)),(0,875))
        pixels=np.asarray(sticker).copy()
        binary=np.uint8(pixels[:,:,3]>50)
        n,labels,stats,_=cv2.connectedComponentsWithStats(binary,8)
        for component in range(1,n):
            if int(stats[component,cv2.CC_STAT_AREA])<=2:
                pixels[:,:,3][labels==component]=0
        sticker=Image.fromarray(pixels,"RGBA")
        filename="DINO_12_"+name+("_BLANK" if not item else "")+"_QA.png"
        sticker.save(OUT/filename)
        qr_bounds=meta["qr"]["bounds"]
        qr_compact=(qr_bounds[0],qr_bounds[1]-120,qr_bounds[2],qr_bounds[3]-120)
        crop=np.asarray(sticker.convert("RGB").crop(qr_compact))
        decoded,_,_=cv2.QRCodeDetector().detectAndDecode(crop)
        if decoded!=DEMO: raise RuntimeError("DINO12_SAMPLE_QR_DECODE_FAILURE")
        if not meta["name"]["passed"] or not meta["item"]["passed"]:
            raise RuntimeError("DINO12_NAME_OR_ITEM_OVERFLOW")
        cases.append({"name":name,"item":item,"text_fit":True,"qr_decodes":True})
        if name=="MIRA":
            pdf=OUT/"DINO_12_97MM_A4_QA.pdf"
            compact.pdf_proof(sticker,pdf)
            pdf_scan=compact.verify_a4_qr(pdf,qr_bounds,DEMO)
            outline=compact.qa_outline(sticker,OUT)
    report={
        "catalog_id":"DINO-12",
        "approved_historical_reference_title":original_info["title"],
        "approved_historical_reference_file":str(REFERENCE.relative_to(ROOT)),
        "approved_historical_reference_sha256":actual_sha,
        "reference_dimensions":[1122,1402],
        "reference_label_source":"DINO-11 approved integrated V6.15 illustrated lower strip",
        "approved_lower_reference_sha256":LABEL_ORIGINAL_SHA,
        "source_scene_resize":[[1122,995],[1122,875]],
        "source_art_replaced":False,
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
    (OUT/"DINO_12_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"design":"DINO-12","identity":original_info["title"],
         "historical_reference_sha256":actual_sha,"case_count":len(cases),
         "A4_QR_verified":pdf_scan,"production_approved":False},indent=2))
if __name__=="__main__":main()
