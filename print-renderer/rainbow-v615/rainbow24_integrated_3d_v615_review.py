#!/usr/bin/env python3
"""RAINBOW-24 Rainbow digital V6.15 renderer: review only, SAMPLE QR, no printing."""
import argparse,hashlib,io,json
from pathlib import Path
import numpy as np,cv2,qrcode,fitz
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
SOURCE_SHA="bb50619f85842fbefd70f141d72de9cfab7f1c1bc3a045f1245673ecd40ae544"
VISUAL_SHA="8e8d258bb278eca02b961688af00b945bf0be6d13dc7775fe8c5850f177595a7"
NAME=(345,756,926,864);ITEM=(373,866,922,970);QR=(1043,685,1272,938)
URL="https://example.com/scanback-review/RAINBOW-24"
CASES=[("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),("ZOE",""),("AARAV","Toy Box")]
def fit(draw,text,bounds,maxsize):
    if not text:return {"ok":True,"blank":True}
    L,T,R,B=bounds
    for size in range(maxsize,15,-1):
        ft=ImageFont.truetype("DejaVuSans-Bold.ttf",size)
        a,b,c,e=draw.textbbox((0,0),text,font=ft)
        if c-a<R-L-25 and e-b<B-T-22:break
    else:raise RuntimeError("TEXT_OVERFLOW "+text)
    draw.text(((L+R-(c-a))/2-a,(T+B-(e-b))/2-b),text,font=ft,fill=(45,20,124))
    return {"ok":True,"font_px":size}
def main(source,art,out):
    source,art,out=Path(source),Path(art),Path(out)
    for f,sha in [(source,SOURCE_SHA),(art,VISUAL_SHA)]:
        if hashlib.sha256(f.read_bytes()).hexdigest()!=sha:raise RuntimeError("SOURCE_IDENTITY_MISMATCH "+str(f))
    if Image.open(source).size!=(1520,1034):raise RuntimeError("SOURCE_DIMENSIONS")
    base=Image.open(art).convert("RGB")
    W,H=base.size
    if (W,H)!=(1501,1048):raise RuntimeError("DERIVED_DIMENSIONS")
    out.mkdir(parents=True,exist_ok=True)
    base.save(out/"RAINBOW_24_INTEGRATED_3D_VISUAL_CANDIDATE.png")
    q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=4,box_size=1)
    q.add_data(URL);q.make(fit=True)
    raw=np.where(np.asarray(q.get_matrix()),0,255).astype("uint8")
    for side in [196,200,204,208,212]:
        qr=np.asarray(Image.fromarray(raw,"L").resize((side,side),Image.Resampling.NEAREST))
        val,_,_=cv2.QRCodeDetector().detectAndDecode(qr)
        if val==URL:break
    else:raise RuntimeError("SAMPLE_QR_BITMAP_UNREADABLE")
    qrimage=Image.fromarray(qr,"L").convert("RGB");tests=[]
    for name,item in CASES:
        im=base.copy();d=ImageDraw.Draw(im)
        d.rounded_rectangle(NAME,radius=43,fill="white")
        d.rounded_rectangle(ITEM,radius=40,fill=(255,224,33))
        nf=fit(d,name.upper(),NAME,63);it=fit(d,item.upper(),ITEM,45)
        d.rounded_rectangle(QR,radius=22,fill="white")
        x=QR[0]+(QR[2]-QR[0]-side)//2
        y=QR[1]+(QR[3]-QR[1]-side)//2
        im.paste(qrimage,(x,y))
        val,_,_=cv2.QRCodeDetector().detectAndDecode(np.asarray(im.crop((x,y,x+side,y+side))))
        if val!=URL:raise RuntimeError("PNG_SAMPLE_QR_FAIL")
        im.save(out/f"RAINBOW_24_{name}_QA.png")
        tests.append({"name":name,"item":item,"name_fit":nf,"item_fit":it,"png_qr_pass":True})
        if name=="MIRA":primary=im;qr_box=(x,y,x+side,y+side)
    pdf=out/"RAINBOW_24_97MM_A4_QA.pdf";c=Canvas(str(pdf),pagesize=(210*mm,297*mm))
    width=97*mm;height=width*H/W
    left=(210*mm-width)/2;bottom=(297*mm-height)/2
    mem=io.BytesIO();primary.save(mem,format="PNG");mem.seek(0)
    c.drawImage(ImageReader(mem),left,bottom,width=width,height=height)
    c.setFont("Helvetica-Bold",10);c.drawCentredString(105*mm,280*mm,"RAINBOW-24 / V6.15 DIGITAL REVIEW ONLY")
    c.setFont("Helvetica",8);c.drawCentredString(105*mm,20*mm,"SAMPLE QR ONLY - COMMERCIAL PRINTING AND DISPATCH BLOCKED")
    c.save()
    with fitz.open(pdf) as document:
        page=document[0];pix=page.get_pixmap(matrix=fitz.Matrix(400/72,400/72),alpha=False)
        pixels=np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width,pix.n)[:,:,:3]
        pt=lambda v:round(v*400/72)
        x,y,x2,y2=qr_box
        L=pt(left+x/W*width)-12;R=pt(left+x2/W*width)+12
        T=pt(297*mm-(bottom+(H-y)/H*height))-12
        B=pt(297*mm-(bottom+(H-y2)/H*height))+12
        val,_,_=cv2.QRCodeDetector().detectAndDecode(pixels[max(0,T):B,max(0,L):R])
        if val!=URL:raise RuntimeError("PDF_SAMPLE_QR_FAIL")
        page.get_pixmap(matrix=fitz.Matrix(1.8,1.8),alpha=False).save(str(out/"RAINBOW_24_A4_RENDER_CHECK.png"))
    raster=np.asarray(base).astype("int16")
    corners=np.concatenate((raster[:75,:75].reshape(-1,3),raster[:75,-75:].reshape(-1,3),raster[-75:,:75].reshape(-1,3),raster[-75:,-75:].reshape(-1,3)))
    delta=np.max(np.abs(raster-np.median(corners,axis=0)),axis=2)
    hsv=cv2.cvtColor(np.asarray(base),cv2.COLOR_RGB2HSV)
    mask=np.uint8((delta>24)|(hsv[:,:,1]>36))*255
    mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,np.ones((33,33),np.uint8))
    _,labels,stats,_=cv2.connectedComponentsWithStats(mask,8)
    idx=1+int(np.argmax(stats[1:,cv2.CC_STAT_AREA]))
    contours,_=cv2.findContours(np.uint8(labels==idx)*255,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    if len(contours)!=1:raise RuntimeError("CUTLINE_NOT_CONNECTED")
    pts=cv2.approxPolyDP(contours[0],3.5,True)[:,0,:]
    path="M "+" L ".join(f"{int(x)},{int(y)}" for x,y in pts)+" Z"
    (out/"RAINBOW_24_DIECUT_REVIEW_ONLY.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><path d="{path}" fill="none" stroke="magenta" stroke-width="3"/></svg>')
    report={"id":"RAINBOW-24","title":"MAGIC TREEHOUSE","source_sha256":SOURCE_SHA,
        "derived_visual_sha256":VISUAL_SHA,"personalization":tests,
        "png_sample_qr_passes":4,"a4_pdf_sample_qr_passes":1,
        "connected_candidate_contour":1,"visual_approval":"PENDING",
        "cutline_printer_approved":False,"historical_exact_match":False,
        "real_qr":False,"commercial_print":False,"checkout":False,"dispatch":False}
    (out/"RAINBOW_24_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"status":"DIGITAL_QA_PASS","approval":"PENDING","png_scans":4,"a4_scans":1}))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source",required=True);p.add_argument("--integrated-visual",required=True);p.add_argument("--out",required=True)
    args=p.parse_args()
    main(args.source,args.integrated_visual,args.out)
