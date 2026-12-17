#!/usr/bin/env python3
"""SPACE-17 integrated 3D V6.15 candidate proof renderer.
Original whale-riders artwork and derived integrated sticker are SHA locked.
No fallback to standalone or generic artwork. SAMPLE QR ONLY.
"""
from pathlib import Path
import argparse,hashlib,io,json
import numpy as np,cv2,qrcode,fitz
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
SOURCE_SHA="50aad95cfb14f4ca4e7ccc143b53aef84827abd93fb8e36ee4d2b8ed32403d7f"
VISUAL_SHA="e191a88f38843d027aa69ed3269e62cd77bb0df20f08b76c04225e92d8cb01bc"
NAME=(236,938,830,1040)
ITEM=(252,1083,819,1156)
QR=(924,918,1139,1139)
FONT="DejaVuSans-Bold.ttf"
URL="https://example.com/scanback-qa/SPACE-17"
def check(path,sha):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=sha:
        raise RuntimeError("SHA_MISMATCH "+str(path)+"; NEVER SUBSTITUTE")
def fitted(d,txt,rect,maxsize):
    if not txt:return {"pass":True,"blank":True}
    L,T,R,B=rect
    for sz in range(maxsize,15,-1):
        ft=ImageFont.truetype(FONT,sz)
        b=d.textbbox((0,0),txt,font=ft)
        if b[2]-b[0]<R-L-20 and b[3]-b[1]<B-T-17:break
    else:raise RuntimeError("TEXT_OVERFLOW "+txt)
    d.text(((L+R-b[2]+b[0])/2-b[0],(T+B-b[3]+b[1])/2-b[1]),
            txt,font=ft,fill=(19,36,115))
    return {"pass":True,"font_size":sz}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source",type=Path,required=True)
    p.add_argument("--integrated-visual",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    check(a.source,SOURCE_SHA);check(a.integrated_visual,VISUAL_SHA)
    base=Image.open(a.integrated_visual).convert("RGB")
    if base.size!=(1254,1254):raise RuntimeError("DERIVED_VISUAL_DIMENSIONS_INVALID")
    if Image.open(a.source).size!=(1501,1048):raise RuntimeError("ORIGINAL_SOURCE_DIMENSIONS_INVALID")
    W,H=base.size;a.out.mkdir(parents=True,exist_ok=True)
    qr=qrcode.QRCode(border=4,box_size=1,error_correction=qrcode.constants.ERROR_CORRECT_M)
    qr.add_data(URL);qr.make(fit=True)
    bits=np.where(np.asarray(qr.get_matrix()),0,255).astype("uint8")
    qimage=Image.fromarray(bits,"L").resize((191,191),Image.Resampling.NEAREST).convert("RGB")
    cases=[]
    for name,item in [("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),
                      ("ZOE",""),("AARAV","Toy Box")]:
        img=base.copy();d=ImageDraw.Draw(img)
        d.rounded_rectangle(NAME,radius=30,fill="white")
        d.rounded_rectangle(ITEM,radius=29,fill=(255,223,56))
        nf=fitted(d,name.upper(),NAME,67)
        it=fitted(d,item.upper(),ITEM,43)
        d.rounded_rectangle(QR,radius=6,fill="white")
        x,y=QR[0]+12,QR[1]+14
        img.paste(qimage,(x,y))
        decoded,_,_=cv2.QRCodeDetector().detectAndDecode(
                np.asarray(img.crop((x,y,x+191,y+191))))
        if decoded!=URL:raise RuntimeError("PNG_SAMPLE_QR_FAILED")
        img.save(a.out/("SPACE_17_"+name+"_QA.png"))
        cases.append({"name":name,"item":item,"name_fit":nf,"item_fit":it,"sample_qr_scan":True})
        if name=="MIRA":primary=img;box=(x,y,x+191,y+191)
    pdf=a.out/"SPACE_17_97MM_A4_QA.pdf"
    cv=Canvas(str(pdf),pagesize=(210*mm,297*mm))
    width=97*mm;height=width*H/W
    left=(210*mm-width)/2;bottom=(297*mm-height)/2
    image_data=io.BytesIO();primary.save(image_data,format="PNG");image_data.seek(0)
    cv.drawImage(ImageReader(image_data),left,bottom,width=width,height=height)
    cv.setFont("Helvetica-Bold",10)
    cv.drawCentredString(105*mm,277*mm,"SPACE-17 / V6.15 DIGITAL REVIEW ONLY")
    cv.setFont("Helvetica",8)
    cv.drawCentredString(105*mm,18*mm,"SAMPLE QR ONLY - PRINTING AND DISPATCH BLOCKED")
    cv.save()
    with fitz.open(pdf) as document:
        page=document[0]
        pmap=page.get_pixmap(matrix=fitz.Matrix(300/72,300/72),alpha=False)
        image=np.frombuffer(pmap.samples,np.uint8).reshape(pmap.height,pmap.width,pmap.n)[:,:,:3]
        px=lambda v:round(v*300/72)
        L,T,R,B=box
        x0=px(left+L/W*width);x1=px(left+R/W*width)
        y0=px(297*mm-(bottom+(H-T)/H*height))
        y1=px(297*mm-(bottom+(H-B)/H*height))
        crop=image[max(0,y0-8):y1+8,max(0,x0-8):x1+8]
        val,_,_=cv2.QRCodeDetector().detectAndDecode(crop)
        if val!=URL:raise RuntimeError("A4_SAMPLE_QR_FAILED")
    # One connected outer silhouette and proposed SVG cutline, review only.
    raster=np.asarray(base).astype("int16")
    corners=np.concatenate((raster[:80,:80].reshape(-1,3),raster[:80,-80:].reshape(-1,3),
                 raster[-80:,:80].reshape(-1,3),raster[-80:,-80:].reshape(-1,3)))
    bgcolor=np.median(corners,axis=0)
    delta=np.max(np.abs(raster-bgcolor),axis=2)
    hsv=cv2.cvtColor(np.asarray(base),cv2.COLOR_RGB2HSV)
    mask=np.uint8((delta>23)|(hsv[:,:,1]>38))*255
    mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,np.ones((31,31),dtype=np.uint8))
    n,labels,stats,_=cv2.connectedComponentsWithStats(mask,8)
    idx=1+int(np.argmax(stats[1:,cv2.CC_STAT_AREA]))
    binary=np.uint8(labels==idx)*255
    paths,_=cv2.findContours(binary,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    if len(paths)!=1:raise RuntimeError("DIECUT_COMPONENT_COUNT_FAILED")
    points=cv2.approxPolyDP(paths[0],2.5,True)[:,0,:]
    dstr="M "+" L ".join(f"{int(x)},{int(y)}" for x,y in points)+" Z"
    (a.out/"SPACE_17_DIECUT_REVIEW_ONLY.svg").write_text(
      f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'
      f'<path d="{dstr}" fill="none" stroke="#f000dc" stroke-width="3"/></svg>')

    record={"id":"SPACE-17","original_sha256":SOURCE_SHA,
        "derived_visual_sha256":VISUAL_SHA,"digital_qa":{"png_sample_qr_pass":4,
        "pdf_sample_qr_pass":True,"editable_names_items":cases},
        "visual_approval":"PENDING","historic_exact_match":False,
        "printer_certified_cutline":False,"candidate_connected_components":1,"real_qr":False,"checkout":False,
        "commercial_printing":False,"dispatch":False}
    (a.out/"SPACE_17_QA_REPORT.json").write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps({"status":"PASS_QA_VISUAL_REVIEW_PENDING","cases":4,
                       "pdf_sample_qr":True}))
if __name__=="__main__":main()
