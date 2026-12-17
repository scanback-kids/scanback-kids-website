#!/usr/bin/env python3
"""DINO-09 single-design rebuild using ACTUAL approved Dino-11 V6.15 lower template.

The blue star, yellow/white illustrated name and item plates, decorative
foliage, ScanBack footer zone and QR frame are sourced from the existing
Dino-11 master (not approximate CSS/PIL redraws). Approved turquoise dome-headed dinosaur source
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
from PIL import Image, ImageDraw, ImageOps, ImageFont, ImageFilter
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
DEFAULT_OUT=ROOT/"print-renderer/dino-v615/dino09-approved-style-output"
DEMO="https://example.com/scanback-qa/DINO-09"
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
    entry=next(x for x in reg["designs"] if x["id"]=="DINO-09")
    art_path=ROOT/entry["artwork_path"]
    sha=hashlib.sha256(art_path.read_bytes()).hexdigest()
    if sha!=entry["artwork_sha256"]:
        raise RuntimeError("APPROVED_DINO09_ARTWORK_SHA256_MISMATCH")
    with Image.open(art_path) as im:art=im.convert("RGB")
    if list(art.size)!=entry["artwork_dimensions_px"]:
        raise RuntimeError("APPROVED_DINO09_DIMENSIONS_MISMATCH")
    with Image.open(TEMPLATE_PATH) as im:template=im.convert("RGBA")
    if template.size!=(WIDTH,HEIGHT):
        raise RuntimeError("V615_REFERENCE_TEMPLATE_DIMENSIONS_MISMATCH")
    return configs,art,template,sha

def contain_scene(art):
    """Full uncropped artwork over softly defocused SAME-art backdrop.

    This is a standard full-frame photo presentation: the complete approved
    image occupies 1122x842 at its correct 4:3 aspect ratio. Background is a
    blurred copy of that same approved file, never a second dinosaur.
    """
    backdrop=ImageOps.fit(art,(WIDTH,1010),Image.Resampling.LANCZOS)
    backdrop=backdrop.filter(ImageFilter.GaussianBlur(radius=43)).convert("RGBA")
    scaled=ImageOps.contain(art.convert("RGBA"),(WIDTH,842),
                            method=Image.Resampling.LANCZOS)
    y=110
    alpha=Image.new("L",scaled.size,255)
    mask=np.asarray(alpha).copy()
    # Softly blend only extreme upper/lower image border into background;
    # every original source pixel remains in the un-cropped layer.
    for i in range(28):
        v=int(255*(i/28)**1.3)
        mask[i,:]=min(int(v),255)
        mask[-i-1,:]=min(int(v),255)
    scaled.putalpha(Image.fromarray(mask,"L"))
    backdrop.alpha_composite(scaled,((WIDTH-scaled.width)//2,y))
    return backdrop

def compose_clean(art,template):
    scene=contain_scene(art)
    merged=Image.new("RGBA",(WIDTH,HEIGHT),(255,255,255,0))
    merged.alpha_composite(scene,(0,0))
    image=np.asarray(merged).copy()
    original=np.asarray(template)
    # Begin source V6.15 illustrated green foliage just above the header.
    # Never blend reference dinosaur/toes from the upper historical image.
    begin,finish=962,1004
    for y in range(begin,finish):
        t=(y-begin)/(finish-begin-1)
        t=t*t*(3-2*t)
        coverage=(original[y,:,3].astype("float32")/255.0)*t
        w=coverage[:,None]
        image[y,:,:3]=np.clip((1-w)*image[y,:,:3].astype("float32")+
                             w*original[y,:,:3].astype("float32"),0,255).astype("uint8")
        image[y,:,3]=255
    image[finish:]=original[finish:]
    image[:,:,3]=np.asarray(template.getchannel("A"))
    # Organic upper cut, preserving face, horns and entire un-cropped animal.
    for x in range(WIDTH):
        dist=abs((x-WIDTH/2)/(WIDTH/2))
        top_y=int(55+38*dist**1.6+7*np.sin(x/86.0))
        image[:max(0,top_y),x,3]=0
    return Image.fromarray(image,"RGBA")

def qa_source_match(image,master,art,sha):
    desired=contain_scene(art)
    check=np.asarray(image.convert("RGB"))[150:850,:,:3]
    target=np.asarray(desired.convert("RGB"))[150:850,:,:3]
    alpha=np.asarray(master.getchannel("A"))[150:850]
    valid=(alpha>240)&(np.asarray(image.getchannel("A"))[150:850]>240)&(np.asarray(desired.getchannel("A"))[150:850]>240)
    if not np.array_equal(check[valid],target[valid]):
        raise RuntimeError("TURQUOISE_DOME_HEADED_DINOSAUR_COMPOSITE_PIXELS_ALTERED")
    return {"catalog_sha256":sha,"approved_turquoise_dome_head_visible_pixels_verified":True,
            "source_aspect_ratio_preserved":True,"source_image_cropped":False,
            "source_canvas_px":list(art.size),
            "source_full_image_shown_before_template_alpha_mask":True,
            "upper_scene_vertical_position_px":110,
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

def create_diecut_review(clean,out):
    """Extract a connected proposal with safety offset, NOT printer-approved CNC."""
    original=np.asarray(clean.getchannel("A"))
    binary=(original>35).astype("uint8")*255
    num,lab,stats,_=cv2.connectedComponentsWithStats(binary,8)
    if num<2:raise RuntimeError("Cannot locate sticker silhouette")
    keep=1+int(np.argmax(stats[1:,4]))
    silhouette=np.where(lab==keep,255,0).astype("uint8")
    # Fill small transparent holes without connecting separate stickers.
    silhouette=cv2.morphologyEx(silhouette,cv2.MORPH_CLOSE,
                                cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    # Offset by 1.5 mm to establish candidate white keyline / cut gap.
    off_px=round(1122*1.5/97)
    kernel=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,
                                    (off_px*2+1,off_px*2+1))
    cut_mask=cv2.dilate(silhouette,kernel)
    outlines,_=cv2.findContours(cut_mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    outline=max(outlines,key=cv2.contourArea)
    approx=cv2.approxPolyDP(outline,1.2,True).reshape(-1,2)
    points=" ".join(f"{int(x)},{int(y)}" for x,y in approx)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="97mm" height="{97*HEIGHT/WIDTH:.4f}mm" viewBox="0 0 {WIDTH} {HEIGHT}"><title>DINO-09 DIE CUT QA ONLY NOT FOR DISPATCH</title><polygon points="{points}" fill="none" stroke="#ff00cc" stroke-width="2"/></svg>'
    (out/"DINO_09_DIECUT_REVIEW_ONLY.svg").write_text(svg,encoding="utf-8")
    overlay=clean.convert("RGBA")
    d=ImageDraw.Draw(overlay)
    d.line([tuple(map(int,p)) for p in approx]+[tuple(map(int,approx[0]))],
           fill="#ff00cc",width=4,joint="curve")
    overlay.save(out/"DINO_09_DIECUT_OVERLAY.png")
    # All actual panel corners should have non-zero distance to artwork edge.
    dist=cv2.distanceTransform(cut_mask,cv2.DIST_L2,cv2.DIST_MASK_PRECISE)
    checks={}
    for label, box in {"name":(288,1041,830,1157),
                       "item":(302,1164,816,1253),
                       "qr":(865,1072,1041,1248)}.items():
        x0,y0,x1,y1=box
        minimum=min(float(dist[y,x]) for x,y in
                    [(x0,y0),(x1,y0),(x0,y1),(x1,y1)])
        checks[label]=round(minimum*97/WIDTH,3)
        if minimum<=0: raise RuntimeError("CUT_CONTOUR_CLIPS_"+label.upper())
    return {"estimated_diecut_offset_mm":1.5,
            "silhouette_vertices":len(approx),
            "cut_contour_qa_only":True,
            "label_qr_minimum_corner_clearance_mm":checks,
            "printer_approved":False}

def pdf_proof(im,out,width_mm):
    h_mm=width_mm*HEIGHT/WIDTH
    path=out/f"DINO_09_V615_{width_mm}mm_A4_QA_ONLY.pdf"
    pdf=canvas.Canvas(str(path),pagesize=(210*mm,297*mm))
    pdf.setTitle("DINO-09 V6.15 source and template QA, not print approved")
    pdf.setFont("Helvetica-Bold",10)
    pdf.drawCentredString(105*mm,285*mm,"SCANBACK KIDS | DINO-09 V6.15 TEMPLATE PROOF")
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
    clean.save(out/"DINO_09_CLEAN_V615_TEMPLATE_QA.png")
    diecut=create_diecut_review(clean,out)
    tests=[]
    for child,item in [("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),
                       ("ZOE",""),("AARAV","Water Bottle")]:
        composed,meta=sticker(clean,cfg,engine,child,item,DEMO)
        tag=child + ("_BLANK" if not item else "")
        composed.save(out/f"DINO_09_{tag}_FILLED_QA.png")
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
            export_preview(path,out,"DINO_09_97mm_A4_PAGE.png")
            # Comparison should carry both approved illustration and
            # filled integrated composite for human visual QA.
            left=ImageOps.contain(art,(640,560))
            right=ImageOps.contain(composed.convert("RGB"),(640,800))
            board=Image.new("RGB",(1410,900),"#f4f6f9")
            board.paste(left,(42,130))
            board.paste(right,(710,45))
            d=ImageDraw.Draw(board)
            d.text((43,36),"Approved DINO-09 Turquoise dome-headed dinosaur",fill="#173867")
            d.text((710,20),"V6.15 template-based proof",fill="#173867")
            board.save(out/"DINO_09_SOURCE_VS_V615_STYLE.jpg",quality=94)
    report={
      "id":"DINO-09","reference_styling":"Actual approved Dino-11 V6.15 master (template used for DINO-09)",
      "catalog_artwork":clean_check,
      "test_cases":tests,
      "diecut_review":diecut,
      "source_artwork_cropped":False,
      "source_reference_artwork_sha256_pass":True,
      "original_DINO09_historical_composite_exact_match":False,
      "nameplate_and_badge_from_verified_approved_v615_template":True,
      "item_region_and_QR_panel_from_verified_approved_v615_template":True,
      "reference_shape_same_as_dino11":True,
      "vendor_diecut_approval":False,
      "commercial_print_approved":False,
      "QR_destinations":"SAMPLE ONLY",
      "status":"CANDIDATE_FOR_VISUAL_REVIEW"
    }
    (out/"DINO_09_V615_APPROVED_STYLE_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"summary":"DINO09_RENDER_SUCCESS",
                      "test_cases":len(tests),
                      "qrs_decoded":sum(t["qr_decodes_from_composite"] for t in tests),
                      "historic_exact_match":False},indent=2))

if __name__=="__main__":main()
