#!/usr/bin/env python3
"""Rebuild DINO-11 compact V6.15 from its REAL verified Blue Ankylosaurus
integrated original. Does NOT use mismapped catalog assets/dino/11.webp.

One-time compact-height adaptation: vertically resize the full 1122x995
historical upper illustrated scene to 1122x875 (no image crop), and append
the original 407px illustrated V6.15 label/QR plate. Same dynamic name/item
and sample-QR engine as prior compact stickers. Review only, no printing.
"""
from __future__ import annotations
import io,json,hashlib,sys
from pathlib import Path
import numpy as np,cv2
from PIL import Image
import fitz
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE))
import compact_source_locked_v615 as compact
import dino11_match_approved_v615_style as mod

REFERENCE=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-masters/dino/11.webp"
CONFIG=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/11.json"
OUT=HERE/"dino11-compact-v615-review"
EXPECTED_SHA="71b51f24712caa66b0521bb3c0da5ff3fd13001f096f5c429cf8c5baad688b6d"
DEMO="https://example.com/scanback-qa/DINO-11"

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    digest=hashlib.sha256(REFERENCE.read_bytes()).hexdigest()
    if digest!=EXPECTED_SHA: raise RuntimeError("VERIFIED_BLUE_ANKYLOSAURUS_MASTER_MISMATCH")
    config=json.loads(CONFIG.read_text(encoding="utf-8"))
    if config["title"]!="Blue Ankylosaurus":
        raise RuntimeError("WRONG_REFERENCE_CONFIG")
    with Image.open(REFERENCE) as im:
        reference=im.convert("RGBA")
    if reference.size!=(1122,1402):raise RuntimeError("REFERENCE_CANVAS_DIMENSIONS_MISMATCH")
    engine=mod.get_engine()
    # Source is the historically approved *entire integrated* 11.webp,
    # not the newer catalog file whose binary is a pink Triceratops.
    # Preserve entire illustrated upper art; do not crop horns, tail or paws.
    upper=reference.crop((0,0,1122,995)).resize((1122,875),Image.Resampling.LANCZOS)
    tests=[]
    for name,item in [("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),
                      ("ZOE",""),("AARAV","Water Bottle")]:
        filled,meta=mod.sticker(reference,config,engine,name,item,DEMO)
        sticker=Image.new("RGBA",(1122,1282),(255,255,255,0))
        sticker.alpha_composite(upper,(0,0))
        sticker.alpha_composite(filled.crop((0,995,1122,1402)),(0,875))
        # The original master has transparent areas. Remove single stray
        # pixel cut islands without changing the character artwork.
        arr=np.asarray(sticker).copy()
        binary=np.uint8(arr[:,:,3]>50)
        n,lab,stats,_=cv2.connectedComponentsWithStats(binary,8)
        for k in range(1,n):
            if int(stats[k,cv2.CC_STAT_AREA])<=2:arr[:,:,3][lab==k]=0
        sticker=Image.fromarray(arr,"RGBA")
        path=OUT/("DINO_11_"+name+("_BLANK" if not item else "")+"_QA.png")
        sticker.save(path)
        qr=meta["qr"]["bounds"]
        box=(qr[0],qr[1]-120,qr[2],qr[3]-120)
        crop=np.asarray(sticker.convert("RGB").crop(tuple(box)))
        decoded,_,_=cv2.QRCodeDetector().detectAndDecode(crop)
        if decoded!=DEMO:raise RuntimeError("DINO11_COMPOSITE_QR_DECODE_FAILURE")
        if not meta["name"]["passed"] or not meta["item"]["passed"]:
            raise RuntimeError("DINO11_NAME_OR_ITEM_FIT_FAILURE")
        tests.append({"name":name,"item":item,"text_fits":True,"QR_decodes":True})
        if name=="MIRA":
            proof=OUT/"DINO_11_97MM_A4_QA.pdf"
            compact.pdf_proof(sticker,proof)
            pdf_verified=compact.verify_a4_qr(proof,qr,DEMO)
            outline=compact.qa_outline(sticker,OUT)
    report={
        "design":"DINO-11",
        "approved_identity":"Blue Ankylosaurus with yellow/orange spikes",
        "source":"original approved V6.15 integrated DINO-11 master",
        "reference":str(REFERENCE.relative_to(ROOT)),
        "approved_master_sha256":digest,
        "approved_master_canvas":[1122,1402],
        "new_catalog_11_webp_is_mismapped":True,
        "full_upper_scene_included_without_crop":True,
        "full_upper_scene_vertically_rescaled_from":[1122,995],
        "full_upper_scene_vertically_rescaled_to":[1122,875],
        "historic_integrated_master_exact_pixel_match":False,
        "compact_97mm_width":True,
        "pdf_qr_verified":pdf_verified,
        "tests":tests,"outline":outline,
        "human_visual_approval":False,
        "real_customer_qr":False,
        "commercial_print_approved":False,
        "dispatch_allowed":False
    }
    (OUT/"DINO_11_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"result":"QA_PASS","identity":"Blue Ankylosaurus","qr_pdf":pdf_verified,
                      "cases":len(tests),"visual_approval":False},indent=2))

if __name__=="__main__":main()
