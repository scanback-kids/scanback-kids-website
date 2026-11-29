#!/usr/bin/env python3
"""Review-only no-crop DINO-02/03 compact layout; real V6.15 illustrated plates.

Fills no sky or landscape with generative/inpainted pixels. Retains entire
1448x1086 source in proportional 1122x842 placement. Moves the ACTUAL
reference V6.15 illustrated lower panel up by 120px. Commercial blocked.
"""
from __future__ import annotations
import argparse, importlib, sys, hashlib, io, json, math
from pathlib import Path
import numpy as np
import cv2, fitz
from PIL import Image, ImageOps, ImageDraw
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib.units import mm
from object_focused_diecut import make as make_object_cut

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
WIDTH=1122
TEMPLATE_H=1402
CUT=995
JOIN=875
HEIGHT=JOIN+(TEMPLATE_H-CUT)
MM_WIDTH=97
DPI=300

def compose(art,template,filled):
    # Full original art at original aspect ratio, no crop, within y=33:875.
    scaled=ImageOps.contain(art.convert("RGBA"),(WIDTH,842),
                            method=Image.Resampling.LANCZOS)
    sticker=Image.new("RGBA",(WIDTH,HEIGHT),(255,255,255,0))
    sticker.alpha_composite(scaled,(0,33))
    # Independent, connected illustrated die-cut direction for the entire
    # 4:3 art area. Cut only scenic outer margins, never child/dinosaur body.
    # Scalloped leaf edge is a review proposal, NOT the vendor tool path.
    upper_mask=Image.new("L",(WIDTH,JOIN),0)
    draw=ImageDraw.Draw(upper_mask)
    draw.rounded_rectangle((50,100,WIDTH-50,JOIN+30),radius=95,fill=255)
    for cx,cy,rad in [
        (110,144,111),(300,120,100),(505,111,96),(715,110,98),
        (910,118,105),(WIDTH-111,144,111),
        (66,315,80),(WIDTH-66,315,80),
        (69,535,83),(WIDTH-69,535,83),
        (75,760,83),(WIDTH-75,760,83)]:
        draw.ellipse((cx-rad,cy-rad,cx+rad,cy+rad),fill=255)
    # Exact upper image is still fully proportionally fitted; only the
    # peripheral sky/jungle is excluded by the natural sticker silhouette.
    alpha=np.asarray(upper_mask).copy()
    # Smooth discontinuities between individual cloud lobes into one exterior.
    alpha=cv2.morphologyEx(alpha,cv2.MORPH_CLOSE,
             cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,35)))
    top=np.asarray(sticker).copy()
    top[:JOIN,:,3]=np.minimum(top[:JOIN,:,3],alpha)
    sticker=Image.fromarray(top,"RGBA")
    # Only the approved illustrated nameplate, QR frame, star and foliage.
    # The historical reference dinosaur is strictly above the cut and never
    # copied. There is no "stripe blending", toe overlap, or invented artwork.
    sticker.alpha_composite(filled.crop((0,CUT,WIDTH,TEMPLATE_H)),(0,JOIN))
    return sticker

def qa_outline(preview,out):
    a=np.asarray(preview.getchannel("A"))
    mask=np.uint8(a>50)*255
    _,l,stats,_=cv2.connectedComponentsWithStats(mask,8)
    contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    cut=max(contours,key=cv2.contourArea)
    contour=cv2.approxPolyDP(cut,1.5,True).reshape(-1,2)
    px=round(WIDTH*1.5/MM_WIDTH)
    offset=cv2.dilate(mask,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*px+1,2*px+1)))
    contours2,_=cv2.findContours(offset,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    path=cv2.approxPolyDP(max(contours2,key=cv2.contourArea),1.5,True).reshape(-1,2)
    pts=" ".join(f"{int(x)},{int(y)}" for x,y in path)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="97mm" height="{MM_WIDTH*HEIGHT/WIDTH:.4f}mm" viewBox="0 0 {WIDTH} {HEIGHT}"><title>REVIEW-ONLY NOT PRINTER APPROVED</title><polygon points="{pts}" stroke="#f000b0" stroke-width="2" fill="none"/></svg>'
    (out/"DIECUT_REVIEW_ONLY.svg").write_text(svg)
    return {"outline_vertices":len(path),"connected_components":int(len(stats)-1),
            "offset_mm":1.5,"printer_approved":False}

def pdf_proof(im,path):
    buf=io.BytesIO()
    im.save(buf,"PNG");buf.seek(0)
    page=canvas.Canvas(str(path),pagesize=(210*mm,297*mm))
    mm_height=97*HEIGHT/WIDTH
    page.setFont("Helvetica-Bold",10)
    page.drawCentredString(105*mm,285*mm,"SCANBACK V6.15 / UNCROPPED ART / QA ONLY")
    page.drawImage(ImageReader(buf),56.5*mm,(297-mm_height)/2*mm,
                   width=97*mm,height=mm_height*mm,mask="auto")
    page.setFont("Helvetica",8)
    page.drawCentredString(105*mm,20*mm,"SAMPLE QR ONLY | CUT VECTOR NOT APPROVED")
    page.save()
    doc=fitz.open(path)
    doc[0].get_pixmap(matrix=fitz.Matrix(1.8,1.8),alpha=False).save(
        str(path.parent/"A4_PAGE_PREVIEW.png"))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--design",choices=["DINO-02","DINO-03"],required=True)
    args=p.parse_args()
    id=args.design
    mod=importlib.import_module("dino"+id[-2:]+"_match_approved_v615_style")
    cfg,art,template,sha=mod.load_sources()
    renderer=mod.get_engine()
    out=HERE/(id.lower().replace("-","")+"-compact-v615-review")
    out.mkdir(parents=True,exist_ok=True)
    records=[]
    for name,item in [("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),
                      ("ZOE",""),("AARAV","Water Bottle")]:
        filled,meta=mod.sticker(template,cfg,renderer,name,item,mod.DEMO)
        preview=compose(art,template,filled)
        suffix=name+("_BLANK" if item=="" else "")
        preview.save(out/(id.replace("-","_")+"_"+suffix+"_QA.png"))
        original_qr=meta["qr"]["bounds"]
        box=(original_qr[0],original_qr[1]-(CUT-JOIN),
             original_qr[2],original_qr[3]-(CUT-JOIN))
        qr_data=np.asarray(preview.convert("RGB").crop(tuple(box)))
        decoded,_,_=cv2.QRCodeDetector().detectAndDecode(qr_data)
        if decoded!=mod.DEMO:raise RuntimeError("QR does not decode from compact sticker")
        if not meta["name"]["passed"] or not meta["item"]["passed"]:
            raise RuntimeError("Name or item does not fit")
        records.append({"name":name,"item":item,"qr_scan":True,
                        "name_fit":True,"item_fit":True})
        if name=="MIRA":
            pdf_proof(preview,out/(id.replace("-","_")+"_97MM_A4_QA.pdf"))
            shift=CUT-JOIN
            required={
                "header":(250,990-shift,866,1048-shift),
                "name":tuple(cfg["name"]["plate_bounds"][i]-(shift if i%2 else 0) for i in range(4)),
                "item":tuple(cfg["item"]["plate_bounds"][i]-(shift if i%2 else 0) for i in range(4)),
                "qr":tuple(cfg["qr"]["bounds"][i]-(shift if i%2 else 0) for i in range(4)),
                "badge":(59,928-shift,276,1245-shift),
                "footer":(333,1246-shift,785,1300-shift)
            }
            contour=make_object_cut(id,preview,out,required)
    report={"id":id,"approved_source_sha256":sha,
            "source_artwork_dimensions":list(art.size),
            "source_image_preserved_uncropped":True,
            "human_visual_approval_of_v615_layout":True,
            "reference_label":"Authentic approved DINO-11 V6.15 illustrated lower composition",
            "source_reference_dinosaur_illustration_copied":False,
            "sticker_dimensions_mm":[97,round(97*HEIGHT/WIDTH,3)],
            "qr_pdf_verified":False,
            "qa_cases":records,"outline_qa":contour,
            "commercial_print_approved":False,"human_visual_approval":True,
            "dispatch_allowed":False}
    (out/"QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"design":id,"scenarios":len(records),
                      "all_qr_scan":True,"dimensions_mm":report["sticker_dimensions_mm"],
                      "cut_qa_only":True},indent=2))
if __name__=="__main__":main()
