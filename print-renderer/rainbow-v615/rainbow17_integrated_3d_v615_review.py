#!/usr/bin/env python3
"""Rainbow-17 Rainbow Dream compact V6.15 SHA-locked digital review.
Original source and derived visual must be provided as exact binaries.
SAMPLE QR only; commercial printing and dispatch prohibited.
"""
import argparse,hashlib,io,json
from pathlib import Path
import numpy as np,cv2,qrcode,fitz
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
SOURCE_SHA="2d581d72a76f601af3d55d5abd233c1e7ab1cee8f2536abdfc7f98c6b4e27028"
VISUAL_SHA="4c6b608e08178330850b18fd8546f8cb5e0a04bf04bbd8e073d1e9f477597590"
NAME=(237,1050,778,1141)
ITEM=(262,1150,773,1254)
QR_PANEL=(828,997,1056,1220)
URL="https://example.com/scanback-review/RAINBOW-17"
CASES=[("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),("ZOE",""),("AARAV","Toy Box")]
FONT="DejaVuSans-Bold.ttf"
def fit(d,txt,box,maxsize):
    if not txt.strip():return {"pass":True,"blank":True}
    l,t,r,b=box
    for size in range(maxsize,15,-1):
        f=ImageFont.truetype(FONT,size)
        a,y,c,e=d.textbbox((0,0),txt,font=f)
        if c-a<=r-l-20 and e-y<=b-t-18:break
    else:raise RuntimeError("TEXT_OVERFLOW: "+txt)
    d.text(((l+r-(c-a))/2-a,(t+b-(e-y))/2-y),txt,font=f,fill=(98,11,161))
    return {"pass":True,"font_px":size}
def generate(source,visual,out):
    source=Path(source);visual=Path(visual);out=Path(out)
    for p,expect in ((source,SOURCE_SHA),(visual,VISUAL_SHA)):
        if hashlib.sha256(p.read_bytes()).hexdigest()!=expect:
            raise RuntimeError("ARTWORK_SHA256_MISMATCH "+str(p))
    if Image.open(source).size!=(1122,1402):raise RuntimeError("SOURCE_DIMENSIONS_MISMATCH")
    base=Image.open(visual).convert("RGB")
    W,H=base.size
    if (W,H)!=(1123,1400):raise RuntimeError("VISUAL_DIMENSIONS_MISMATCH")
    out.mkdir(parents=True,exist_ok=True)
    qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=4,box_size=1)
    qr.add_data(URL);qr.make(fit=True)
    raw=np.where(np.asarray(qr.get_matrix()),0,255).astype("uint8")
    for side in (196,192,200,188,204):
        a=np.asarray(Image.fromarray(raw,"L").resize((side,side),Image.Resampling.NEAREST))
        decoded,_,_=cv2.QRCodeDetector().detectAndDecode(a)
        if decoded==URL:break
    else:raise RuntimeError("DEMO_QR_GENERATION_FAILED")
    qi=Image.fromarray(a,"L").convert("RGB")
    qx=QR_PANEL[0]+(QR_PANEL[2]-QR_PANEL[0]-side)//2
    qy=QR_PANEL[1]+(QR_PANEL[3]-QR_PANEL[1]-side)//2
    cases=[]
    for name,item in CASES:
        im=base.copy();d=ImageDraw.Draw(im)
        d.rounded_rectangle(NAME,radius=42,fill="white")
        d.rounded_rectangle(ITEM,radius=40,fill=(255,224,45))\n        d.rectangle((292,1216,375,1239),fill=(255,224,45))
        n=fit(d,name.upper(),NAME,63)
        i=fit(d,item.upper(),ITEM,43)
        d.rounded_rectangle(QR_PANEL,radius=12,fill="white")
        im.paste(qi,(qx,qy))
        decoded,_,_=cv2.QRCodeDetector().detectAndDecode(np.asarray(im.crop((qx,qy,qx+side,qy+side))))
        if decoded!=URL:raise RuntimeError("PNG_QR_SCAN_FAIL "+name)
        im.save(out/f"RAINBOW_17_{name}_QA.png")
        cases.append({"name":name,"item":item,"name_fit":n,"item_fit":i,"png_qr":True})
        if name=="MIRA":primary=im
    pdf=out/"RAINBOW_17_97MM_A4_QA.pdf"
    c=Canvas(str(pdf),pagesize=(210*mm,297*mm))
    width=97*mm;height=width*H/W
    left=(210*mm-width)/2;bottom=(297*mm-height)/2
    b=io.BytesIO();primary.save(b,format="PNG");b.seek(0)
    c.drawImage(ImageReader(b),left,bottom,width=width,height=height)
    c.setFont("Helvetica-Bold",10)
    c.drawCentredString(105*mm,280*mm,"RAINBOW-17 / FAIRY GARDEN / V6.15 REVIEW")
    c.setFont("Helvetica",8)
    c.drawCentredString(105*mm,20*mm,"DEMO QR ONLY - COMMERCIAL PRINT AND DISPATCH BLOCKED")
    c.save()
    with fitz.open(pdf) as document:
        page=document[0];pix=page.get_pixmap(matrix=fitz.Matrix(400/72,400/72),alpha=False)
        pixels=np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width,pix.n)[:,:,:3]
        scale=lambda v:round(v*400/72)
        l=scale(left+qx/W*width);r=scale(left+(qx+side)/W*width)
        t=scale(297*mm-(bottom+(H-qy)/H*height))
        btm=scale(297*mm-(bottom+(H-qy-side)/H*height))
        decoded,_,_=cv2.QRCodeDetector().detectAndDecode(pixels[t-10:btm+10,l-10:r+10])
        if decoded!=URL:raise RuntimeError("PDF_QR_SCAN_FAILED")
        page.get_pixmap(matrix=fitz.Matrix(1.7,1.7),alpha=False).save(str(out/"RAINBOW_17_A4_RENDER_CHECK.png"))
    raster=np.asarray(base)
    mask=np.uint8(np.min(raster,axis=2)<225)*255
    mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8))
    _,labels,stats,_=cv2.connectedComponentsWithStats(mask,8)
    k=1+int(np.argmax(stats[1:,cv2.CC_STAT_AREA]))
    contours,_=cv2.findContours(np.uint8(labels==k)*255,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    if len(contours)!=1:raise RuntimeError("CUTLINE_COMPONENT_FAIL")
    pts=cv2.approxPolyDP(contours[0],3.5,True)[:,0,:]
    p="M "+" L ".join(f"{int(x)},{int(y)}" for x,y in pts)+" Z"
    (out/"RAINBOW_17_DIECUT_REVIEW_ONLY.svg").write_text(
      f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><path d="{p}" stroke="magenta" fill="none" stroke-width="3"/></svg>')
    report={"design_id":"RAINBOW-17","display_title":"FAIRY GARDEN",
        "source_sha256":SOURCE_SHA,"derived_visual_sha256":VISUAL_SHA,
        "source_dimensions":[1520,1034],"derived_visual_dimensions":[W,H],
        "png_sample_qr_scans":4,"a4_pdf_sample_qr_scans":1,"fit_cases":cases,
        "provisional_connected_contour":1,"qr_side_at_97mm_mm":round(97*side/W,2),
        "user_visual_approval":"PENDING","printer_certified":False,
        "commercial_printing":False,"real_qr":False,"paid_checkout":False,"dispatch":False}
    (out/"RAINBOW_17_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"result":"DIGITAL_QA_PASS","png_qr":4,"a4_qr":1,"awaiting_visual_approval":True}))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source",required=True);p.add_argument("--integrated-visual",required=True);p.add_argument("--out",required=True)
    a=p.parse_args();generate(a.source,a.integrated_visual,a.out)
