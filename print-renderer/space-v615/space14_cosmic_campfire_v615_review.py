#!/usr/bin/env python3
"""SPACE-14 Cosmic Campfire: SHA-locked V6.15 DIGITAL REVIEW. No commercial release."""
import argparse,hashlib,io,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
import numpy as np, cv2, qrcode, fitz

SOURCE_SHA="36fef0bfa220a2270330ce4cea781b5ed5a981a37fc6557828d614e3df422e6d"
VISUAL_SHA="0eac24d1c07d9826b11802a6ee21dcd4a31c0f0b015824a593d9dc87686a5696"
NAME=(205,905,742,1037)
ITEM=(258,1069,715,1150)
QR_PANEL=(768,868,1048,1148)
QR_ORIGIN=(795,890)
QR_SIDE=230
CASES=[("MIRA","SCHOOL BAG"),("KRISHNAANSH","SCHOOL WATER BOTTLE"),("ZOE",""),("AARAV","TOY BOX")]
DEMO_URL="https://example.com/scanback-review/SPACE-14"
def render(source,visual,out):
    source,visual,out=Path(source),Path(visual),Path(out)
    for p,h in ((source,SOURCE_SHA),(visual,VISUAL_SHA)):
        if hashlib.sha256(p.read_bytes()).hexdigest()!=h:raise RuntimeError("SHA-256 mismatch: "+str(p))
    if Image.open(source).size!=(1501,1048):raise RuntimeError("Source size mismatch")
    base=Image.open(visual).convert("RGB")
    if base.size!=(1254,1254):raise RuntimeError("Derived visual size mismatch")
    out.mkdir(parents=True,exist_ok=True)
    qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=4,box_size=1)
    qr.add_data(DEMO_URL);qr.make(fit=True)
    bits=np.where(np.asarray(qr.get_matrix()),0,255).astype("uint8")
    code=Image.fromarray(bits,"L").resize((QR_SIDE,QR_SIDE),Image.Resampling.NEAREST).convert("RGB")
    detector=cv2.QRCodeDetector()
    if detector.detectAndDecode(np.asarray(code))[0]!=DEMO_URL:raise RuntimeError("QR generation failed")
    def textfit(draw,label,box,maxsize):
        if not label:return
        l,t,r,b=box
        for size in range(maxsize,14,-1):
            f=ImageFont.truetype("DejaVuSans-Bold.ttf",size)
            a,y,c,z=draw.textbbox((0,0),label,font=f)
            w,h=c-a,z-y
            if w<r-l-28 and h<b-t-18:break
        else:raise RuntimeError("Text overflow: "+label)
        draw.text(((l+r-w)/2-a,(t+b-h)/2-y),label,font=f,fill="#5D08A6")
    for name,item in CASES:
        img=base.copy();draw=ImageDraw.Draw(img)
        draw.rounded_rectangle(NAME,radius=45,fill=(255,253,255))
        draw.rounded_rectangle(ITEM,radius=33,fill=(255,230,33))
        textfit(draw,name,NAME,61);textfit(draw,item,ITEM,39)
        draw.rounded_rectangle(QR_PANEL,radius=25,fill="white")
        x,y=QR_ORIGIN;img.paste(code,QR_ORIGIN)
        if detector.detectAndDecode(np.asarray(img.crop((x-7,y-7,x+QR_SIDE+7,y+QR_SIDE+7))))[0]!=DEMO_URL:
            raise RuntimeError("PNG QR failed: "+name)
        img.save(out/("SPACE_14_"+name+"_QA.png"))
        if name=="MIRA":primary=img
    pdf=out/"SPACE_14_97MM_A4_REVIEW.pdf"
    c=Canvas(str(pdf),pagesize=(210*mm,297*mm))
    w=97*mm; l=(210*mm-w)/2;b=(297*mm-w)/2
    f=io.BytesIO();primary.save(f,format="PNG");f.seek(0)
    c.drawImage(ImageReader(f),l,b,width=w,height=w)
    c.setFont("Helvetica-Bold",10)
    c.drawCentredString(105*mm,280*mm,"SPACE-14 / COSMIC CAMPFIRE / V6.15 DIGITAL REVIEW")
    c.setFont("Helvetica",8)
    c.drawCentredString(105*mm,17*mm,"DEMONSTRATION QR ONLY - COMMERCIAL PRINTING AND DISPATCH BLOCKED")
    c.save()
    with fitz.open(pdf) as doc:
        pix=doc[0].get_pixmap(matrix=fitz.Matrix(400/72,400/72),alpha=False)
        arr=np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width,pix.n)[:,:,:3]
        s=400/72
        x,y=QR_ORIGIN
        x0=round((l+(x-5)/1254*w)*s);x1=round((l+(x+QR_SIDE+5)/1254*w)*s)
        y0=round((297*mm-b-(1254-y+5)/1254*w)*s)
        y1=round((297*mm-b-(1254-y-QR_SIDE-5)/1254*w)*s)
        if detector.detectAndDecode(arr[y0:y1,x0:x1])[0]!=DEMO_URL:
            raise RuntimeError("A4 QR failed")
    (out/"SPACE_14_QA_REPORT.json").write_text(json.dumps({
        "source_sha256":SOURCE_SHA,"integrated_visual_sha256":VISUAL_SHA,
        "name_item_cases":4,"png_demo_qr_decodes":4,"a4_demo_qr_decodes":1,
        "visual_approval":"PENDING","physical_print_tested":False,
        "printer_cutline_certified":False,"commercial_printing":False,
        "paid_checkout":False,"real_customer_qr":False,"dispatch":False
    },indent=2)+"\n")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source",required=True)
    p.add_argument("--integrated-visual",required=True)
    p.add_argument("--out",required=True)
    args=p.parse_args()
    render(args.source,args.integrated_visual,args.out)
