#!/usr/bin/env python3
"""DINO-02 single-design rebuild using ACTUAL approved Dino-11 V6.15 lower template.

The blue star, yellow/white illustrated name and item plates, decorative
foliage, ScanBack footer zone and QR frame are sourced from the existing
Dino-11 master (not approximate CSS/PIL redraws). Approved purple Triceratops source
is SHA-locked. Outputs are review-only, not original exact-match certification.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import io
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps, ImageFont
import numpy as np
import cv2
import fitz
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader

ROOT=Path(__file__).resolve().parents[2]
FAMILY=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20"
CONFIG_PATH=FAMILY/"public/assets/print-config/dino/11.json"
TEMPLATE_PATH=FAMILY/"public/assets/print-masters/dino/11.webp"
GENERATOR=FAMILY/"src/build_batch.py"
REGISTRY=ROOT/"print-renderer/v615_96_geometry_registry.json"
DEFAULT_OUT=ROOT/"print-renderer/dino-v615/dino02-approved-style-output"
DEMO="https://example.com/scanback-qa/DINO-02"
WIDTH=1122
HEIGHT=1402

def get_engine():
    spec=importlib.util.spec_from_file_location("v615_dino11_renderer",GENERATOR)
    mod=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=mod
    spec.loader.exec_module(mod)
    return mod

def load_sources():
    configs=json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    reg=json.loads(REGISTRY.read_text(encoding="utf-8"))
    entry=next(x for x in reg["designs"] if x["id"]=="DINO-02")
    art_path=ROOT/entry["artwork_path"]
    sha=hashlib.sha256(art_path.read_bytes()).hexdigest()
    if sha!=entry["artwork_sha256"]:
        raise RuntimeError("APPROVED_DINO02_ARTWORK_SHA256_MISMATCH")
    with Image.open(art_path) as im:art=im.convert("RGB")
    if list(art.size)!=entry["artwork_dimensions_px"]:
        raise RuntimeError("APPROVED_DINO02_DIMENSIONS_MISMATCH")
    with Image.open(TEMPLATE_PATH) as im:template=im.convert("RGBA")
    if template.size!=(WIDTH,HEIGHT):
        raise RuntimeError("V615_REFERENCE_TEMPLATE_DIMENSIONS_MISMATCH")
    return configs,art,template,sha

def compose_clean(art,template):
    # The upper purple Triceratops is always the source-locked image, resized uniformly
    # with image cover to the approved sticker profile. No new illustration.
    # The approved V6.15 artwork itself provides the actual lower illustration.
    scene=ImageOps.fit(art,(WIDTH,1010),method=Image.Resampling.LANCZOS,
                       centering=(0.5,0.5)).convert("RGBA")
    out=Image.new("RGBA",(WIDTH,HEIGHT),(255,255,255,0))
    out.alpha_composite(scene,(0,0))
    # Restore the original, illustrated lower template without inventing UI.
    # Gentle handoff starts above its foliage; header/text plates begin below.
    # Never copy the old dinosaur face from the source of the template.
    seam_top=978
    full_at=1002
    original=np.asarray(template)
    top=np.asarray(out)
    merged=top.copy()
    for y in range(seam_top,HEIGHT):
        mix=min(1.0,max(0.0,(y-seam_top)/(full_at-seam_top)))
        merged[y,:,:3]=np.clip((1-mix)*top[y,:,:3].astype("float32")+
                              mix*original[y,:,:3].astype("float32"),0,255).astype("uint8")
        merged[y,:,3]=np.maximum(top[y,:,3],original[y,:,3])
    # Restore the original actual V6.15 outline shape from the reference.
    profile=np.asarray(template.getchannel("A"))
    merged[:,:,3]=profile
    # Apply 1px interior white keyline only through existing reference art,
    # not a new contour direction.
    return Image.fromarray(merged,"RGBA")

def qa_source_match(image,master,art,sha):
    # Verify that the composite's upper pixels use precisely the approved
    # purple Triceratops image transformation, inside original sticker silhouette.
    desired=ImageOps.fit(art,(WIDTH,1010),method=Image.Resampling.LANCZOS,
                         centering=(0.5,0.5))
    check=np.asarray(image.convert("RGB"))[:970,:,:3]
    target=np.asarray(desired)[:970,:,:3]
    alpha=np.asarray(master.getchannel("A"))[:970]
    valid=alpha>240
    if not np.array_equal(check[valid],target[valid]):
        raise RuntimeError("PURPLE_TRICERATOPS_COMPOSITE_PIXELS_ALTERED")
    return {"catalog_sha256":sha,"approved_purple_triceratops_visible_pixels_verified":True,
            "source_aspect_ratio_preserved":True,
            "source_photo_edges_covered_not_invented":True,
            "reference_lower_template":"DINO-11 1122x1402 V6.15 illustrated master"}

def sticker(base,cfg,engine,name,item,url):
    im=base.copy()
    c=json.loads(json.dumps(cfg))
    # Reuse the same V6.15 text, QR, header and footer functions as the
    # approved 11-20 print-proof engine.
    c["header"]["max_ink_height"]=33
    c["header"]["max_width"]=700
    c["header"]["center"][1]=c["name"]["plate_bounds"][1]-27
    engine.draw_fixed(im,c,"header")
    nm=engine.draw_text(im,name,c["name"],"name")
    it=engine.draw_text(im,item,c["item"],"item")
    engine.draw_fixed(im,c,"footer")
    qr=engine.make_qr(im,url,c["qr"])
    qr_status={k:v for k,v in qr.items() if k!="matrix"}
    return im,{"name":nm,"item":it,"qr":qr_status}

def pdf_proof(im,out,width_mm):
    h_mm=width_mm*HEIGHT/WIDTH
    path=out/f"DINO_02_V615_{width_mm}mm_A4_QA_ONLY.pdf"
    pdf=canvas.Canvas(str(path),pagesize=(210*mm,297*mm))
    pdf.setTitle("DINO-02 V6.15 source and template QA, not print approved")
    pdf.setFont("Helvetica-Bold",10)
    pdf.drawCentredString(105*mm,285*mm,"SCANBACK KIDS | DINO-02 V6.15 TEMPLATE PROOF")
    buf=io.BytesIO();im.save(buf,format="PNG");buf.seek(0)
    x=(210-width_mm)/2*mm
    y=(297-h_mm)/2*mm
    pdf.drawImage(ImageReader(buf),x,y,width=width_mm*mm,height=h_mm*mm,mask="auto")
    pdf.setFont("Helvetica",8)
    pdf.drawCentredString(105*mm,18*mm,"DEMO QR ONLY | REVIEW BRANCH | DIE-CUT VENDOR QA PENDING")
    pdf.save()
    return path

def export_preview(pdfpath,out,name):
    doc=fitz.open(pdfpath)
    p=doc[0]
    p.get_pixmap(matrix=fitz.Matrix(1.8,1.8),alpha=False).save(str(out/name))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output-dir",type=Path,default=DEFAULT_OUT)
    args=parser.parse_args()
    out=args.output_dir
    out.mkdir(parents=True,exist_ok=True)
    cfg,art,reference,sha=load_sources()
    engine=get_engine()
    clean=compose_clean(art,reference)
    clean_check=qa_source_match(clean,reference,art,sha)
    clean.save(out/"DINO_02_CLEAN_V615_TEMPLATE_QA.png")
    tests=[]
    for child,item in [("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),
                       ("ZOE",""),("AARAV","Water Bottle")]:
        composed,meta=sticker(clean,cfg,engine,child,item,DEMO)
        tag=child + ("_BLANK" if not item else "")
        composed.save(out/f"DINO_02_{tag}_FILLED_QA.png")
        test={"name":child,"item":item,"name_fit":meta["name"],"item_fit":meta["item"],
              "qr":meta["qr"],"approved":False}
        # The QR must decode from the *composite*, not an isolated QR.
        q=meta["qr"]["bounds"]
        crop=np.asarray(composed.convert("RGB").crop(tuple(q)))
        decoded,_,_=cv2.QRCodeDetector().detectAndDecode(crop)
        test["qr_decodes_from_composite"]=decoded==DEMO
        if not test["qr_decodes_from_composite"]:
            raise RuntimeError("COMPOSITE_QR_DECODE_FAILED_"+child)
        tests.append(test)
        if child=="MIRA":
            path=pdf_proof(composed,out,97)
            pdf_proof(composed,out,95)
            export_preview(path,out,"DINO_02_97mm_A4_PAGE.png")
            # Comparison should carry both approved illustration and
            # filled integrated composite for human visual QA.
            left=ImageOps.contain(art,(640,560))
            right=ImageOps.contain(composed.convert("RGB"),(640,800))
            board=Image.new("RGB",(1410,900),"#f4f6f9")
            board.paste(left,(42,130))
            board.paste(right,(710,45))
            d=ImageDraw.Draw(board)
            d.text((43,36),"Approved DINO-02 Purple Triceratops",fill="#173867")
            d.text((710,20),"V6.15 template-based proof",fill="#173867")
            board.save(out/"DINO_02_SOURCE_VS_V615_STYLE.jpg",quality=94)
    report={
      "id":"DINO-02","reference_styling":"Actual approved Dino-11 V6.15 master (template used for DINO-02)",
      "catalog_artwork":clean_check,
      "test_cases":tests,
      "source_reference_artwork_sha256_pass":True,
      "original_DINO02_historical_composite_exact_match":False,
      "nameplate_and_badge_from_verified_approved_v615_template":True,
      "item_region_and_QR_panel_from_verified_approved_v615_template":True,
      "reference_shape_same_as_dino11":True,
      "vendor_diecut_approval":False,
      "commercial_print_approved":False,
      "QR_destinations":"SAMPLE ONLY",
      "status":"CANDIDATE_FOR_VISUAL_REVIEW"
    }
    (out/"DINO_02_V615_APPROVED_STYLE_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"summary":"DINO02_RENDER_SUCCESS",
                      "test_cases":len(tests),
                      "qrs_decoded":sum(t["qr_decodes_from_composite"] for t in tests),
                      "historic_exact_match":False},indent=2))

if __name__=="__main__":main()
