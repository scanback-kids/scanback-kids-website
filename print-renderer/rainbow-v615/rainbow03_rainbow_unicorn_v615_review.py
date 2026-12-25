#!/usr/bin/env python3
"""RAINBOW-03 Rainbow Unicorn, source-locked V6.15 digital REVIEW renderer.
This is not a commercial print or fulfillment authorization.
Dependencies: Pillow, qrcode, numpy, opencv-python, reportlab, PyMuPDF.
"""
import argparse,hashlib,io,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
import cv2,numpy as np,qrcode,fitz

SOURCE_SHA="c4db49fea0940fe2cac0eed0fe084b56369b5035af8e01657ab5e8280de29c28"
VISUAL_SHA="01609d9d28ec4a2a930921c8c9486fa2b216f07416c480d35969131d4e4f605c"
URL="https://example.com/scanback-review/RAINBOW-03"
CASES=[("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),("ZOE",""),("AARAV","Toy Box")]
NAME=(213,915,720,1035)
ITEM=(248,1073,704,1144)
PANEL=(774,895,1020,1138)
QR_ORIGIN=(799,920)
QR_SIDE=196
def render(source,visual,out_dir):
    source,visual,out=Path(source),Path(visual),Path(out_dir)
    for p,sha in ((source,SOURCE_SHA),(visual,VISUAL_SHA)):
        if hashlib.sha256(p.read_bytes()).hexdigest()!=sha: raise RuntimeError("SHA256 identity mismatch: "+str(p))
    if Image.open(source).size!=(1122,1402):raise RuntimeError("Original dimensions mismatch")
    base=Image.open(visual).convert("RGB")
    if base.size!=(1254,1254):raise RuntimeError("Derived dimensions mismatch")
    out.mkdir(parents=True,exist_ok=True)
    qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=4,box_size=1)
    qr.add_data(URL);qr.make(fit=True)
    bits=np.where(np.asarray(qr.get_matrix()),0,255).astype("uint8")
    code=Image.fromarray(bits,"L").resize((QR_SIDE,QR_SIDE),Image.Resampling.NEAREST).convert("RGB")
    det=cv2.QRCodeDetector()
    if det.detectAndDecode(np.asarray(code))[0]!=URL:raise RuntimeError("QR generation failure")
    def fitted(d,s,rect,maxsize):
        if not s:return
        l,t,r,b=rect
        for z in range(maxsize,15,-1):
            font=ImageFont.truetype("DejaVuSans-Bold.ttf",z)
            a,y,c,e=d.textbbox((0,0),s,font=font)
            w,h=c-a,e-y
            if w<r-l-24 and h<b-t-16:break
        else:raise RuntimeError("Text overflow "+s)
        d.text(((l+r-w)/2-a,(t+b-h)/2-y),s,font=font,fill=(109,11,154))
    for name,item in CASES:
        im=base.copy();d=ImageDraw.Draw(im)
        d.rounded_rectangle(NAME,radius=45,fill=(255,253,255))
        d.rounded_rectangle(ITEM,radius=28,fill=(255,230,22))
        fitted(d,name,NAME,61);fitted(d,item.upper(),ITEM,36)
        d.rounded_rectangle(PANEL,radius=20,fill="white")
        im.paste(code,QR_ORIGIN)
        x,y=QR_ORIGIN
        if det.detectAndDecode(np.asarray(im.crop((x-8,y-8,x+QR_SIDE+8,y+QR_SIDE+8))))[0]!=URL:
            raise RuntimeError("PNG QR scan failed for "+name)
        im.save(out/("RAINBOW_03_"+name+"_QA.png"))
        if name=="MIRA":primary=im
    pdf=out/"RAINBOW_03_97MM_A4_REVIEW.pdf"
    c=Canvas(str(pdf),pagesize=(210*mm,297*mm))
    w=97*mm;x=(210*mm-w)/2;y=(297*mm-w)/2
    stream=io.BytesIO();primary.save(stream,format="PNG");stream.seek(0)
    c.drawImage(ImageReader(stream),x,y,width=w,height=w)
    c.setFont("Helvetica-Bold",11)
    c.drawCentredString(105*mm,279*mm,"RAINBOW-03 / RAINBOW UNICORN / V6.15 DIGITAL REVIEW")
    c.setFont("Helvetica",8)
    c.drawCentredString(105*mm,18*mm,"DEMONSTRATION QR ONLY - COMMERCIAL PRINTING AND DISPATCH BLOCKED")
    c.save()
    with fitz.open(pdf) as doc:
        page=doc[0];pix=page.get_pixmap(matrix=fitz.Matrix(400/72,400/72),alpha=False)
        arr=np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width,pix.n)[:,:,:3]
        sc=lambda z:round(z*400/72)
        qx,qy=QR_ORIGIN
        left=sc(x+(qx-5)/1254*w);right=sc(x+(qx+QR_SIDE+5)/1254*w)
        top=sc(297*mm-y-(1254-(qy-5))/1254*w)
        bottom=sc(297*mm-y-(1254-(qy+QR_SIDE+5))/1254*w)
        if det.detectAndDecode(arr[top:bottom,left:right])[0]!=URL:
            raise RuntimeError("A4 PDF QR scan failed")
    (out/"RAINBOW_03_RENDER_QA.json").write_text(json.dumps({
      "png_qr_passes":4,"pdf_qr_passes":1,"source_sha256":SOURCE_SHA,
      "visual_sha256":VISUAL_SHA,"user_visual_approval":"PENDING",
      "real_customer_qr":False,"commercial_printing":False,
      "paid_checkout":False,"dispatch":False,"printer_diecut_certified":False
    },indent=2)+"\n")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source",required=True)
    p.add_argument("--integrated-visual",required=True)
    p.add_argument("--out",required=True)
    a=p.parse_args()
    render(a.source,a.integrated_visual,a.out)
