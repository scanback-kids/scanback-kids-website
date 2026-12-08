#!/usr/bin/env python3
"""ScanBack Kids locked compact V6.15 technical proof for SPACE-11 through SPACE-14.
USER VISUAL APPROVAL: 11, 12, and 13 only. 14 is a QA candidate. Source binaries are not
contained in this text commit; they must match exact recorded SHA-256.
Never allocate customer QR, permit printing, payments, or dispatch.
"""
import argparse, hashlib, json, math, io
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, cv2, qrcode, fitz
from scipy.interpolate import splprep, splev
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader

W,H=1300,1400
FONTPATH='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
EXPECTED={
11:('b889dbb7de348318d8da64970ad7c66d04b0e845a70aea9b0a0c07b6416a2813','STAR HUGGER'),
12:('2272df60e92958fa6727ac3260e9355f30fb3f11ec429d8776f00f9fabbe6e68','COSMIC KITTEN'),
13:('1c766a58c8b69e6315a2f25b54f04c56d99a9232a2b489ce41e7b62186875b2f','STAR COMMANDER'),
14:('434c8e437a3c97390a3caaf310cd0aa9fbf88dc8c1653de9e2724c8de47ba846','COSMIC CAMPFIRE')}
NAMEBOX=(196,1048,815,1148)
ITEMBOX=(263,1191,777,1271)
QRBOX=(902,1001,1187,1286)
ANCHORS=[(150,100),(234,51),(335,45),(428,70),(500,27),(609,35),(691,49),(801,23),(919,40),(1000,78),(1112,73),(1183,123),(1235,231),(1240,370),(1222,520),(1242,678),(1227,853),(1260,961),(1268,1150),(1213,1295),(1115,1348),(1000,1361),(890,1378),(763,1364),(641,1377),(536,1367),(423,1380),(304,1353),(206,1327),(132,1275),(85,1164),(88,1032),(70,903),(78,778),(52,634),(67,509),(51,370),(69,223)]
xy=np.asarray(ANCHORS,dtype=float)
tck,_=splprep([xy[:,0],xy[:,1]],s=1700,per=True,k=3)
PATH=[(int(round(x)),int(round(y))) for x,y in np.asarray(splev(np.linspace(0,1,600,endpoint=False),tck)).T]

def rounded(d,b,r,fill,outline=None,width=1):
    d.rounded_rectangle(b,radius=r,fill=fill,outline=outline,width=width)

def write_fitted(d,value,bounds,color,maxsize):
    if not value.strip():return {'ok':True,'blank':True}
    x0,y0,x1,y1=bounds
    for z in range(maxsize,13,-1):
        f=ImageFont.truetype(FONTPATH,z)
        a,b,c,e=d.textbbox((0,0),value,font=f)
        if c-a<=x1-x0-25 and e-b<=y1-y0-20:break
    else:raise ValueError('TEXT_OVERFLOW:'+value)
    d.text(((x0+x1-(c-a))/2-a,(y0+y1-(e-b))/2-b),value,font=f,fill=color)
    return {'ok':True,'font_px':z}

def base_from_source(original,title):
    bg=np.zeros((H,W,4),dtype=np.uint8)
    for y in range(H):
        t=max(0,min(1,(y-810)/470))
        bg[y,:,:3]=[int(9+21*t),15,int(86+48*t)]
        bg[y,:,3]=255
    canvas=Image.fromarray(bg,'RGBA')
    canvas.alpha_composite(original.resize((1185,827),Image.Resampling.LANCZOS),(58,87))
    plate=Image.new('RGBA',(W,H));d=ImageDraw.Draw(plate)
    rounded(d,(62,777,1244,1373),150,(46,16,132,255))
    a=np.asarray(plate).copy()
    for y in range(770,875):
        t=max(0,min(1,(y-772)/102))
        a[y,:,3]=(a[y,:,3].astype(float)*t).astype('uint8')
    canvas.alpha_composite(Image.fromarray(a,'RGBA'))
    d=ImageDraw.Draw(canvas)
    d.arc((72,746,1198,1116),178,350,fill=(233,58,247,255),width=17)
    d.arc((91,761,1201,1112),178,345,fill=(255,207,55,255),width=5)
    for x,y,s in [(149,951,20),(1158,908,25),(194,1274,19),(841,1318,19)]:
        pts=[(x+(s if i%2==0 else s*.45)*math.cos(i*math.pi/5-math.pi/2),
              y+(s if i%2==0 else s*.45)*math.sin(i*math.pi/5-math.pi/2)) for i in range(10)]
        d.polygon(pts,fill=(255,216,52,255))
    rounded(d,(180,878,1117,1021),70,(83,22,172,255),(248,88,247,255),12)
    rounded(d,(210,890,1090,1008),51,(57,20,152,255),(255,191,72,255),5)
    write_fitted(d,title,(258,903,1031,989),(255,235,128,255),83)
    rounded(d,(179,1033,836,1166),56,(19,150,254,255),(245,250,255,255),9)
    rounded(d,(191,1045,824,1154),48,(248,252,255,255))
    rounded(d,(246,1180,806,1290),48,(255,180,23,255),(255,250,233,255),8)
    rounded(d,(257,1190,795,1278),43,(255,224,80,255))
    rounded(d,(880,981,1211,1308),38,(4,154,235,255),(219,245,255,255),9)
    rounded(d,(893,995,1198,1295),27,(255,255,255,255))
    mask=Image.new('L',(W,H),0)
    ImageDraw.Draw(mask).polygon(PATH,fill=255)
    mask=mask.filter(ImageFilter.GaussianBlur(3))
    edge=mask.filter(ImageFilter.MaxFilter(37))
    backing=Image.new('RGBA',(W,H),(255,255,255,0));backing.putalpha(edge)
    canvas.putalpha(Image.fromarray(np.minimum(np.asarray(canvas.getchannel('A')),np.asarray(mask)).astype('uint8')))
    backing.alpha_composite(canvas)
    return backing,mask

def personalize(base,name,item,url):
    img=base.copy();d=ImageDraw.Draw(img)
    rounded(d,NAMEBOX,27,(249,252,255,255))
    rounded(d,ITEMBOX,22,(255,223,81,255))
    a=write_fitted(d,name.upper(),NAMEBOX,(22,45,112,255),64)
    b=write_fitted(d,item.upper(),ITEMBOX,(22,45,112,255),44)
    q=qrcode.QRCode(box_size=1,border=4,error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(url);q.make(fit=True)
    bits=np.where(np.asarray(q.get_matrix()),0,255).astype('uint8')
    square=Image.fromarray(bits,'L').resize((265,265),Image.Resampling.NEAREST).convert('RGBA')
    rounded(d,QRBOX,6,(255,255,255,255))
    L,T=QRBOX[0]+10,QRBOX[1]+10
    img.alpha_composite(square,(L,T))
    decoded,_,_=cv2.QRCodeDetector().detectAndDecode(np.asarray(img.convert('RGB').crop((L,T,L+265,T+265))))
    if decoded!=url:raise RuntimeError('PNG_QR_DECODE_FAILED:'+name)
    return img,(L,T,L+265,T+265),a,b

def render_pdf(img,path,qr_bounds,url,design):
    c=Canvas(str(path),pagesize=(210*mm,297*mm))
    w,h=97*mm*W/H,97*mm
    x,y=(210*mm-w)/2,(297*mm-h)/2
    bio=io.BytesIO();img.convert('RGB').save(bio,format='PNG');bio.seek(0)
    c.drawImage(ImageReader(bio),x,y,width=w,height=h)
    c.setFont('Helvetica-Bold',11)
    c.drawCentredString(105*mm,280*mm,'SCANBACK SPACE-%02d / V6.15 REVIEW'%design)
    c.setFont('Helvetica',8)
    c.drawCentredString(105*mm,23*mm,'SAMPLE QR ONLY - NOT FOR PRINT OR DISPATCH')
    c.save()
    doc=fitz.open(path);page=doc[0]
    L,T,R,B=qr_bounds
    rect=fitz.Rect(x+L/W*w-5,297*mm-(y+(H-T)/H*h)-5,
                  x+R/W*w+5,297*mm-(y+(H-B)/H*h)+5)
    pix=page.get_pixmap(matrix=fitz.Matrix(4,4),clip=rect,alpha=False)
    ar=np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width,pix.n)[:,:,:3]
    val,_,_=cv2.QRCodeDetector().detectAndDecode(ar)
    if val!=url:raise RuntimeError('A4_QR_DECODE_FAILED')
    doc.close()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--design',type=int,choices=(11,12,13,14),required=True)
    ap.add_argument('--source',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    sha,title=EXPECTED[args.design]
    if hashlib.sha256(args.source.read_bytes()).hexdigest()!=sha:
        raise RuntimeError('APPROVED_SOURCE_SHA_MISMATCH; NO FALLBACK')
    source=Image.open(args.source).convert('RGBA')
    if source.size!=(1501,1048):raise RuntimeError('SOURCE_DIMENSIONS_MISMATCH')
    args.out.mkdir(parents=True,exist_ok=True)
    base,mask=base_from_source(source,title)
    base.save(args.out/f'SPACE_{args.design:02d}_LAYOUT_CANDIDATE.png')
    count=cv2.connectedComponents(np.uint8(np.asarray(mask)>127),8)[0]-1
    if count!=1:raise RuntimeError('CUT_CONTOUR_DISCONNECTED')
    tests=[]
    for name,item in [('MIRA','School Bag'),('KRISHNAANSH','School Water Bottle'),('ZOE',''),('AARAV','Toy Box')]:
        url=f'https://example.com/scanback-review/SPACE-{args.design:02d}'
        img,box,nfit,ifit=personalize(base,name,item,url)
        img.save(args.out/f'SPACE_{args.design:02d}_{name}_QA.png')
        if name=='MIRA':render_pdf(img,args.out/f'SPACE_{args.design:02d}_97MM_A4_QA.pdf',box,url,args.design)
        tests.append({'name':name,'item':item,'name_fit':nfit,'item_fit':ifit,'qr_png':True})
    svg=' '.join(('M' if i==0 else 'L')+f'{a},{b}' for i,(a,b) in enumerate(PATH))+' Z'
    (args.out/f'SPACE_{args.design:02d}_DIECUT_REVIEW_ONLY.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><path d="{svg}" fill="none" stroke="magenta" stroke-width="3"/></svg>')
    report={'id':f'SPACE-{args.design:02d}','source_sha256':sha,'source_identity_verified':True,
       'cases':tests,'png_qr_passed':4,'a4_qr_passed':True,'connected_contour_components':count,
       'user_visual_approval':args.design in (11,12,13), 'space14_user_visual_approval':'PENDING' if args.design==14 else 'NOT_APPLICABLE',
       'exact_historical_composite_certified':False,'diecut_printer_approved':False,
       'sample_qr_only':True,'paid_checkout':False,'commercial_printing':False,'dispatch':False}
    (args.out/f'SPACE_{args.design:02d}_QA_REPORT.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'design':args.design,'source_sha256':sha,'cases':len(tests),'pdf_qr_passed':True,'contour_count':count}))
if __name__=='__main__':main()
