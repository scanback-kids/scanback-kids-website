#!/usr/bin/env python3
"""SPACE-23 SHA-locked compact V6.15 candidate renderer, digital review only.
The original source and derived visual must be supplied as files with these exact
SHA256 hashes. Never replace missing files with thumbnails or alternate artwork.
Only SAMPLE QRs are emitted. Commercial release/dispatch remains blocked.
"""
from pathlib import Path
import argparse,hashlib,io,json
import numpy as np,cv2,qrcode,fitz
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
SOURCE_SHA="771a848545101a1bf614c688ea37649f4e579e7e61b53740d423c183ee0ad415"
VISUAL_SHA="54d2a998c85e54bccec04b119a03451054c6927a339f09e2ae1a483ecacc21be"
NAME=(255,910,733,989)
ITEM=(264,1024,731,1098)
QR=(785,883,1019,1096)
QR_POS=(810,899)
QR_SIDE=184
URL="https://example.com/scanback-qa/SPACE-23"
CASES=[("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),
       ("ZOE",""),("AARAV","Toy Box")]
FONT="DejaVuSans-Bold.ttf"
def verify(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise RuntimeError("ARTWORK_SHA_MISMATCH: "+str(path))
def fit(draw,text,box,maxsize):
    if not text.strip(): return {"pass":True,"blank":True}
    L,T,R,B=box
    for size in range(maxsize,15,-1):
        font=ImageFont.truetype(FONT,size)
        a,b,c,e=draw.textbbox((0,0),text,font=font)
        if c-a<R-L-15 and e-b<B-T-12:break
    else:raise RuntimeError("TEXT_OVERFLOW "+text)
    draw.text(((L+R-(c-a))/2-a,(T+B-(e-b))/2-b),text,font=font,fill=(38,17,111))
    return {"pass":True,"font_px":size}
def run(source,visual,out):
    source=Path(source);visual=Path(visual);out=Path(out)
    verify(source,SOURCE_SHA);verify(visual,VISUAL_SHA)
    if Image.open(source).size!=(1501,1048):raise RuntimeError("SOURCE_DIMENSIONS")
    base=Image.open(visual).convert("RGB")
    if base.size!=(1312,1199):raise RuntimeError("VISUAL_DIMENSIONS")
    W,H=base.size;out.mkdir(parents=True,exist_ok=True)
    base.save(out/"SPACE_23_INTEGRATED_3D_VISUAL_CANDIDATE.png")
    qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=4,box_size=1)
    qr.add_data(URL);qr.make(fit=True)
    bits=np.where(np.asarray(qr.get_matrix()),0,255).astype("uint8")
    qr_image=Image.fromarray(bits,"L").resize((QR_SIDE,QR_SIDE),Image.Resampling.NEAREST).convert("RGB")
    results=[]
    for name,item in CASES:
        im=base.copy();d=ImageDraw.Draw(im)
        d.rounded_rectangle(NAME,radius=35,fill="white")
        d.rounded_rectangle(ITEM,radius=31,fill=(255,226,31))
        nfit=fit(d,name.upper(),NAME,63)
        ifit=fit(d,item.upper(),ITEM,42)
        d.rounded_rectangle(QR,radius=18,fill="white")
        x,y=QR_POS
        im.paste(qr_image,(x,y))
        val,_,_=cv2.QRCodeDetector().detectAndDecode(np.asarray(im.crop((x,y,x+QR_SIDE,y+QR_SIDE))))
        if val!=URL:raise RuntimeError("PNG_SAMPLE_QR_FAILURE: "+name)
        im.save(out/f"SPACE_23_{name}_QA.png")
        results.append({"name":name,"item":item,"name_fit":nfit,"item_fit":ifit,"png_qr":True})
        if name=="MIRA":primary=im
    pdf=out/"SPACE_23_97MM_A4_QA.pdf"
    c=Canvas(str(pdf),pagesize=(210*mm,297*mm))
    pw=97*mm;ph=pw*H/W
    left=(210*mm-pw)/2;bottom=(297*mm-ph)/2
    b=io.BytesIO();primary.save(b,format="PNG");b.seek(0)
    c.drawImage(ImageReader(b),left,bottom,width=pw,height=ph)
    c.setFont("Helvetica-Bold",10)
    c.drawCentredString(105*mm,280*mm,"SPACE-23 / V6.15 DIGITAL REVIEW")
    c.setFont("Helvetica",8)
    c.drawCentredString(105*mm,20*mm,"SAMPLE QR ONLY - COMMERCIAL PRINT AND DISPATCH BLOCKED")
    c.save()
    with fitz.open(pdf) as document:
        page=document[0]
        pix=page.get_pixmap(matrix=fitz.Matrix(350/72,350/72),alpha=False)
        rgb=np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width,pix.n)[:,:,:3]
        scale=lambda v:round(v*350/72)
        x,y=QR_POS
        L=scale(left+x/W*pw)-10;R=scale(left+(x+QR_SIDE)/W*pw)+10
        T=scale(297*mm-(bottom+(H-y)/H*ph))-10
        B=scale(297*mm-(bottom+(H-y-QR_SIDE)/H*ph))+10
        decoded,_,_=cv2.QRCodeDetector().detectAndDecode(rgb[T:B,L:R])
        if decoded!=URL:raise RuntimeError("A4_SAMPLE_QR_FAILURE")
        page.get_pixmap(matrix=fitz.Matrix(1.7,1.7),alpha=False).save(str(out/"SPACE_23_A4_RENDER_CHECK.png"))
    raster=np.asarray(base).astype("int16")
    corners=np.concatenate((raster[:60,:60].reshape(-1,3),raster[:60,-60:].reshape(-1,3),
                             raster[-60:,:60].reshape(-1,3),raster[-60:,-60:].reshape(-1,3)))
    delta=np.max(np.abs(raster-np.median(corners,axis=0)),axis=2)
    hsv=cv2.cvtColor(np.asarray(base),cv2.COLOR_RGB2HSV)
    mask=np.uint8((delta>25)|(hsv[:,:,1]>38))*255
    mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8))
    _,labels,stats,_=cv2.connectedComponentsWithStats(mask,8)
    idx=1+int(np.argmax(stats[1:,cv2.CC_STAT_AREA]))
    contours,_=cv2.findContours(np.uint8(labels==idx)*255,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    if len(contours)!=1:raise RuntimeError("DIECUT_CONNECTED_COMPONENT_CHECK")
    pts=cv2.approxPolyDP(contours[0],3.5,True)[:,0,:]
    path="M "+" L ".join(f"{int(x)},{int(y)}" for x,y in pts)+" Z"
    (out/"SPACE_23_DIECUT_REVIEW_ONLY.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><path d="{path}" fill="none" stroke="magenta" stroke-width="3"/></svg>')
    report={"design":"SPACE-23","title":"SPACE PUPPY","source_sha256":SOURCE_SHA,
        "integrated_visual_sha256":VISUAL_SHA,"personalization_cases":results,
        "png_sample_qr_scans":4,"a4_pdf_sample_qr_scans":1,"connected_contour_candidates":1,
        "visual_approval":"PENDING","exact_original_composite":False,
        "printer_approved_cutline":False,"real_qr_allocation":False,
        "commercial_printing":False,"paid_checkout":False,"dispatch":False}
    (out/"SPACE_23_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"qa":"DIGITAL_PASS","design":"SPACE-23","cases":4,"a4_qr":True}))
if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("--source",required=True)
    a.add_argument("--integrated-visual",required=True)
    a.add_argument("--out",required=True)
    x=a.parse_args()
    run(x.source,x.integrated_visual,x.out)
