#!/usr/bin/env python3
"""SPACE-19 Alien Friends — SHA-locked V6.15 review renderer.
Requires exact original alien-trio WebP and integrated candidate PNG.
Generates editable personalizations, scan-tested SAMPLE QR, A4 PDF, QA JSON.
No commercial printing, checkout, real QR allocation or dispatch.
"""
from pathlib import Path
import argparse, hashlib, io, json
import cv2, numpy as np, qrcode, fitz
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
SOURCE_SHA='bc5f1fc13dccd5deb14ee5f591cce826e596e9fbd3a3e2201bdb8d5ab62d01b0'
VISUAL_SHA='e8c1a551fa231fb1e3286dd74728aac9b1b7e6f0c08107ebbab2243562eab587'
NAME=(220,925,781,1038)
ITEM=(275,1068,746,1140)
QR=(873,839,1130,1106)
QR_POS=(884,851)
QR_SIZE=234
URL='https://example.com/scanback-qa/SPACE-19'
FONT='DejaVuSans-Bold.ttf'
CASES=[('MIRA','School Bag'),('KRISHNAANSH','School Water Bottle'),
       ('ZOE',''),('AARAV','Toy Box')]
def fit(d,txt,rect,maxsize):
    if not txt.strip():return {'fits':True,'blank':True}
    L,T,R,B=rect
    for size in range(maxsize,16,-1):
        f=ImageFont.truetype(FONT,size)
        a,b,c,e=d.textbbox((0,0),txt,font=f)
        if c-a < R-L-24 and e-b < B-T-16:break
    else:raise RuntimeError('TEXT_OVERFLOW:'+txt)
    d.text(((L+R-(c-a))/2-a,(T+B-(e-b))/2-b),txt,font=f,fill=(28,22,112))
    return {'fits':True,'font_px':size}
def sha_lock(path,expected):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise RuntimeError('UNVERIFIED_BINARY:'+str(path))
def run(source,visual,out):
    source=Path(source);visual=Path(visual);out=Path(out)
    sha_lock(source,SOURCE_SHA);sha_lock(visual,VISUAL_SHA)
    if Image.open(source).size!=(1501,1048):raise RuntimeError('ORIGINAL_DIMENSIONS')
    base=Image.open(visual).convert('RGB')
    if base.size!=(1254,1254):raise RuntimeError('VISUAL_DIMENSIONS')
    W,H=base.size;out.mkdir(parents=True,exist_ok=True)
    base.save(out/'SPACE_19_INTEGRATED_3D_VISUAL_CANDIDATE.png')
    qr=qrcode.QRCode(border=4,box_size=1,error_correction=qrcode.constants.ERROR_CORRECT_M)
    qr.add_data(URL);qr.make(fit=True)
    bit=np.where(np.asarray(qr.get_matrix()),0,255).astype('uint8')
    qi=Image.fromarray(bit,'L').resize((QR_SIZE,QR_SIZE),Image.Resampling.NEAREST).convert('RGB')
    cases=[]
    for name,item in CASES:
        im=base.copy();d=ImageDraw.Draw(im)
        d.rounded_rectangle(NAME,radius=27,fill='white')
        d.rounded_rectangle(ITEM,radius=21,fill=(255,222,55))
        nfit=fit(d,name.upper(),NAME,59)
        ifit=fit(d,item.upper(),ITEM,43)
        d.rounded_rectangle(QR,radius=8,fill='white')
        x,y=QR_POS;im.paste(qi,(x,y))
        decode,_,_=cv2.QRCodeDetector().detectAndDecode(np.asarray(im.crop((x,y,x+QR_SIZE,y+QR_SIZE))))
        if decode!=URL:raise RuntimeError('PNG_QR_FAIL:'+name)
        im.save(out/f'SPACE_19_{name}_QA.png')
        cases.append({'name':name,'item':item,'name_fit':nfit,'item_fit':ifit,'png_qr_pass':True})
        if name=='MIRA':main=im
    pdf=out/'SPACE_19_97MM_A4_QA.pdf'
    c=Canvas(str(pdf),pagesize=(210*mm,297*mm))
    pw=97*mm;ph=pw*H/W
    left=(210*mm-pw)/2;bottom=(297*mm-ph)/2
    bio=io.BytesIO();main.save(bio,format='PNG');bio.seek(0)
    c.drawImage(ImageReader(bio),left,bottom,width=pw,height=ph)
    c.setFont('Helvetica-Bold',10)
    c.drawCentredString(105*mm,280*mm,'SPACE-19 / V6.15 3D DIGITAL REVIEW')
    c.setFont('Helvetica',8)
    c.drawCentredString(105*mm,18*mm,'SAMPLE QR ONLY - COMMERCIAL PRINT AND DISPATCH BLOCKED')
    c.save()
    with fitz.open(pdf) as document:
        page=document[0]
        pix=page.get_pixmap(matrix=fitz.Matrix(300/72,300/72),alpha=False)
        arr=np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width,pix.n)[:,:,:3]
        pt=lambda v:round(v*300/72)
        x,y=QR_POS
        L=pt(left+x/W*pw);R=pt(left+(x+QR_SIZE)/W*pw)
        T=pt(297*mm-(bottom+(H-y)/H*ph))
        B=pt(297*mm-(bottom+(H-y-QR_SIZE)/H*ph))
        decoded,_,_=cv2.QRCodeDetector().detectAndDecode(arr[max(0,T-8):B+8,max(0,L-8):R+8])
        if decoded!=URL:raise RuntimeError('PDF_QR_FAIL')
        page.get_pixmap(matrix=fitz.Matrix(1.8,1.8),alpha=False).save(str(out/'SPACE_19_A4_RENDER_CHECK.png'))
    # Connected external candidate silhouette, NOT a printer-certified cutline.
    raster=np.asarray(base).astype('int16')
    corners=np.concatenate((raster[:75,:75].reshape(-1,3),raster[:75,-75:].reshape(-1,3),
                 raster[-75:,:75].reshape(-1,3),raster[-75:,-75:].reshape(-1,3)))
    delta=np.max(np.abs(raster-np.median(corners,axis=0)),axis=2)
    hsv=cv2.cvtColor(np.asarray(base),cv2.COLOR_RGB2HSV)
    mask=np.uint8((delta>24)|(hsv[:,:,1]>35))*255
    mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,np.ones((35,35),np.uint8))
    _,labels,stats,_=cv2.connectedComponentsWithStats(mask,8)
    largest=1+int(np.argmax(stats[1:,cv2.CC_STAT_AREA]))
    paths,_=cv2.findContours(np.uint8(labels==largest)*255,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    if len(paths)!=1:raise RuntimeError('DISCONNECTED_CUTLINE')
    points=cv2.approxPolyDP(paths[0],3.5,True)[:,0,:]
    d='M '+' L '.join(f'{int(x)},{int(y)}' for x,y in points)+' Z'
    (out/'SPACE_19_DIECUT_REVIEW_ONLY.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><path d="{d}" stroke="#ff00dd" stroke-width="3" fill="none"/></svg>')
    report={'id':'SPACE-19','title':'ALIEN FRIENDS','source_sha256':SOURCE_SHA,
        'derived_visual_sha256':VISUAL_SHA,'cases':cases,'png_sample_qr_passes':4,
        'a4_pdf_sample_qr_pass':True,'connected_candidate_cutline_components':1,
        'visual_approval':'PENDING','historical_exact_match':False,'printer_cutline_approved':False,
        'sample_qr_only':True,'commercial_printing':False,'paid_checkout':False,
        'real_qr_allocation':False,'dispatch':False}
    (out/'SPACE_19_QA_REPORT.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'status':'DIGITAL_QA_PASS_VISUAL_APPROVAL_PENDING','png_qr':4,'pdf_qr':True}))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',required=True)
    p.add_argument('--integrated-visual',required=True)
    p.add_argument('--out',required=True)
    a=p.parse_args()
    run(a.source,a.integrated_visual,a.out)
