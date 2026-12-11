#!/usr/bin/env python3
"""DINO-19 compact V6.15 review based on approved standalone 3D artwork.

The illustration is the verified assets/print-masters/dino/19.webp standalone
3D master, not the already-integrated historical print composition.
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
REFERENCE=ROOT/"assets/print-masters/dino/19.webp"
CONFIG19=FAMILY/"public/assets/print-config/dino/19.json"
LABEL_REFERENCE=FAMILY/"public/assets/print-masters/dino/11.webp"
LABEL_CONFIG=FAMILY/"public/assets/print-config/dino/11.json"
REGISTRY=ROOT/"print-renderer/v615_96_geometry_registry.json"
OUT=HERE/"dino19-approved-3d-v615-review"
DEMO="https://example.com/scanback-qa/DINO-19"
LABEL_ORIGINAL_SHA="71b51f24712caa66b0521bb3c0da5ff3fd13001f096f5c429cf8c5baad688b6d"
DINO19_ORIGINAL_SHA="efa622b648677eefca329bd6cfa317c84b8b6bbea5f9a5b7f272176875499292"

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    original_info=json.loads(CONFIG19.read_text(encoding="utf-8"))
    label_info=json.loads(LABEL_CONFIG.read_text(encoding="utf-8"))
    assert original_info["title"]=="Orange Pachycephalosaurus", "DINO19_IDENTITY_CONFIG_MISMATCH"
    assert original_info["design"]=="19", "DINO19_NUMBER_MISMATCH"
    assert label_info["title"]=="Blue Ankylosaurus", "DINO11_LABEL_REFERENCE_MISMATCH"
    actual_sha=hashlib.sha256(REFERENCE.read_bytes()).hexdigest()
    registry=json.loads(REGISTRY.read_text(encoding="utf-8"))
    record=next(x for x in registry["designs"] if x["id"]=="DINO-19")
    if record["artwork_path"]!="assets/print-masters/dino/19.webp" or record["artwork_sha256"]!=DINO19_ORIGINAL_SHA:
        raise RuntimeError("APPROVED_3D_MASTER_REGISTRY_MISMATCH")
    if actual_sha!=DINO19_ORIGINAL_SHA:
        raise RuntimeError("DINO19_APPROVED_REFERENCE_SHA_MISMATCH")
    if hashlib.sha256(LABEL_REFERENCE.read_bytes()).hexdigest()!=LABEL_ORIGINAL_SHA:
        raise RuntimeError("DINO11_APPROVED_LABEL_REFERENCE_SHA_MISMATCH")
    with Image.open(REFERENCE) as img:
        original=img.convert("RGBA")
    with Image.open(LABEL_REFERENCE) as img:
        label_base=img.convert("RGBA")
    if original.size!=(1448,1086) or label_base.size!=(1122,1402):
        raise RuntimeError("APPROVED_REFERENCE_CANVAS_NOT_1122x1402")
    # Preserve the entire approved 3D illustration in the compact scene,
    # proportional 4:3 scaling, never crop head, tail, or background.
    from PIL import ImageOps
    upper=ImageOps.contain(original,(1122,842),method=Image.Resampling.LANCZOS)
    if upper.size!=(1122,842):raise RuntimeError("STANDALONE_ART_SIZE_UNEXPECTED")
    render_engine=engine_mod.get_engine()
    cases=[]
    pdf_scan=False
    for name,item in [("MIRA","Jacket"),
                      ("KRISHNAANSH","School Water Bottle"),
                      ("ZOE",""),("AARAV","Jacket")]:
        filled,meta=engine_mod.sticker(label_base,label_info,render_engine,name,item,DEMO)
        sticker=Image.new("RGBA",(1122,1282),(255,255,255,0))
        sticker.alpha_composite(upper,(0,33))
        sticker.alpha_composite(filled.crop((0,995,1122,1402)),(0,875))
        pixels=np.asarray(sticker).copy()
        binary=np.uint8(pixels[:,:,3]>50)
        n,labels,stats,_=cv2.connectedComponentsWithStats(binary,8)
        for component in range(1,n):
            if int(stats[component,cv2.CC_STAT_AREA])<=2:
                pixels[:,:,3][labels==component]=0
        sticker=Image.fromarray(pixels,"RGBA")
        filename="DINO_19_3D_"+name+("_BLANK" if not item else "")+"_QA.png"
        sticker.save(OUT/filename)
        qr_bounds=meta["qr"]["bounds"]
        qr_compact=(qr_bounds[0],qr_bounds[1]-120,qr_bounds[2],qr_bounds[3]-120)
        crop=np.asarray(sticker.convert("RGB").crop(qr_compact))
        decoded,_,_=cv2.QRCodeDetector().detectAndDecode(crop)
        if decoded!=DEMO: raise RuntimeError("DINO19_SAMPLE_QR_DECODE_FAILURE")
        if not meta["name"]["passed"] or not meta["item"]["passed"]:
            raise RuntimeError("DINO19_NAME_OR_ITEM_OVERFLOW")
        cases.append({"name":name,"item":item,"text_fit":True,"qr_decodes":True})
        if name=="MIRA":
            pdf=OUT/"DINO_19_3D_97MM_A4_QA.pdf"
            compact.pdf_proof(sticker,pdf)
            pdf_scan=compact.verify_a4_qr(pdf,qr_bounds,DEMO)
            outline=compact.qa_outline(sticker,OUT)
    report={
        "catalog_id":"DINO-19",
        "approved_historical_reference_title":original_info["title"],
        "approved_historical_reference_file":str(REFERENCE.relative_to(ROOT)),
        "approved_historical_reference_sha256":actual_sha,
        "reference_dimensions":[1448,1086],
        "reference_label_source":"DINO-11 approved integrated V6.15 illustrated lower strip",
        "approved_lower_reference_sha256":LABEL_ORIGINAL_SHA,
        "source_scene_resize":[[1448,1086],[1122,842]],
        "source_art_replaced":True,
        "artwork_source_type":"approved 3D standalone master",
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
    (OUT/"DINO_19_3D_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"design":"DINO-19","identity":original_info["title"],
         "historical_reference_sha256":actual_sha,"case_count":len(cases),
         "A4_QR_verified":pdf_scan,"production_approved":False},indent=2))
if __name__=="__main__":main()
