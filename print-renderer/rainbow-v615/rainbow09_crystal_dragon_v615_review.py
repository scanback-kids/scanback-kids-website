#!/usr/bin/env python3
"""Rainbow-09 Crystal Dragon V6.15 review-only renderer; commercial release blocked."""
import argparse, hashlib, io, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
import qrcode, cv2, numpy as np, fitz

SOURCE_SHA="65d7e6974813a5304447ee75356c4c8d1b4901d596d5f20d71e3686e0f05fadf"
VISUAL_SHA="08f062c35e7acb0406bafefd7ab931777181627881776213febff90f7a6fe888"
URL="https://example.com/scanback-review/RAINBOW-09"
CASES=[("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),("ZOE",""),("AARAV","Toy Box")]
def main(original, visual, output):
    original,visual,out=Path(original),Path(visual),Path(output)
    for p,expected in ((original,SOURCE_SHA),(visual,VISUAL_SHA)):
        if hashlib.sha256(p.read_bytes()).hexdigest()!=expected:raise RuntimeError("SHA256 identity mismatch: "+str(p))
    if Image.open(original).size!=(1122,1402):raise RuntimeError("original dimensions mismatch")
    base=Image.open(visual).convert("RGB")
    if base.size!=(1218,1292):raise RuntimeError("derived dimensions mismatch")
    out.mkdir(parents=True,exist_ok=True)
    qr=qrcode.QRCode(border=4,error_correction=qrcode.constants.ERROR_CORRECT_M)
    qr.add_data(URL);qr.make(fit=True)
    raw=np.where(np.array(qr.get_matrix()),0,255).astype("uint8")
    code=Image.fromarray(raw,"L").resize((216,216),Image.Resampling.NEAREST).convert("RGB")
    detector=cv2.QRCodeDetector()
    if detector.detectAndDecode(np.asarray(code))[0]!=URL:raise RuntimeError("invalid QR")
    results=[]
    def draw_fitted(d,t,rect,maxsize):
        if not t:return True
        l,top,r,bottom=rect
        for size in range(maxsize,15,-1):
            font=ImageFont.truetype("DejaVuSans-Bold.ttf",size)
            a,y,c,z=d.textbbox((0,0),t,font=font)
            w,h=c-a,z-y
            if w<r-l-24 and h<bottom-top-18:break
        else:raise RuntimeError("label overflow")
        d.text(((l+r-w)/2-a,(top+bottom-h)/2-y),t,font=font,fill=(106,10,159))
    for name,item in CASES:
        im=base.copy();d=ImageDraw.Draw(im)
        d.rounded_rectangle((208,960,684,1077),radius=48,fill=(255,254,255))
        d.rounded_rectangle((257,1110,684,1192),radius=36,fill=(255,234,20))
        draw_fitted(d,name,(214,970,681,1067),62)
        draw_fitted(d,item.upper(),(260,1117,678,1184),39)
        d.rounded_rectangle((749,935,988,1178),radius=12,fill="white")
        im.paste(code,(757,944))
        dec,_,_=detector.detectAndDecode(np.asarray(im.crop((752,939,978,1170))))
        if dec!=URL:raise RuntimeError("PNG QR failure "+name)
        im.save(out/("RAINBOW_09_"+name+"_QA.png"))
        results.append({"name":name,"item":item,"png_demo_qr":"PASS"})
        if name=="MIRA":primary=im
    pdf=out/"RAINBOW_09_97MM_A4_REVIEW.pdf"
    c=Canvas(str(pdf),pagesize=(210*mm,297*mm))
    w=97*mm;h=w*1292/1218;l=(210*mm-w)/2;b=(297*mm-h)/2
    stream=io.BytesIO();primary.save(stream,"PNG");stream.seek(0)
    c.drawImage(ImageReader(stream),l,b,width=w,height=h)
    c.setFont("Helvetica-Bold",10);c.drawCentredString(105*mm,281*mm,"RAINBOW-09 / CRYSTAL DRAGON / V6.15 REVIEW")
    c.setFont("Helvetica",8);c.drawCentredString(105*mm,17*mm,"DEMONSTRATION QR ONLY - NO PRINT OR DISPATCH");c.save()
    with fitz.open(pdf) as doc:
        page=doc[0];pix=page.get_pixmap(matrix=fitz.Matrix(400/72,400/72),alpha=False)
        arr=np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width,pix.n)[:,:,:3]
        sf=400/72
        x0=round((l+750/1218*w)*sf);x1=round((l+980/1218*w)*sf)
        y0=round((297*mm-b-(1292-937)/1292*h)*sf)
        y1=round((297*mm-b-(1292-1167)/1292*h)*sf)
        dec,_,_=detector.detectAndDecode(arr[y0:y1,x0:x1])
        if dec!=URL:raise RuntimeError("A4 PDF QR scan failed")
    (out/"RAINBOW_09_RENDER_REPORT.json").write_text(json.dumps({"cases":results,"png_qr_passes":4,"a4_qr_passes":1,"visual_approval":"PENDING","printer_certified":False,"commercial_printing":False,"paid_checkout":False,"real_customer_qr":False,"dispatch":False},indent=2)+"\n")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source",required=True);p.add_argument("--integrated-visual",required=True);p.add_argument("--out",required=True)
    a=p.parse_args();main(a.source,a.integrated_visual,a.out)
