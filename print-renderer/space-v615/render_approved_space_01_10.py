#!/usr/bin/env python3
"""Review-only approved Nov 12 SPACE-01..10 reference-composite renderer.
FAIL CLOSED if any approved reference PNG is absent, altered or mis-mapped.
The image is a raster VISUAL reference, not recovered layered master code.
SAMPLE QR ONLY, no production, checkout, dispatch or print approval.
"""
import json,hashlib,io,sys
from pathlib import Path
import numpy as np,cv2,qrcode,fitz
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
REF=HERE/"approved-visual-references"
OUT=HERE/"approved-reference-qa"
MANIFEST=HERE/"approved-space-01-10-reference-manifest.json"
FONT="DejaVuSans-Bold.ttf"
# Coordinates are plate INTERIORS, original 1254px artwork; borders retained.
# The coordinates apply only to the ten exact SHA-locked visual references.
BOXES={
 1:((335,927,845,1028),(413,1049,812,1118),(933,869,1146,1073)),
 2:((390,901,866,995),(413,1031,831,1101),(930,816,1157,1031)),
 3:((415,943,900,1040),(458,1057,838,1126),(952,803,1140,1007)),
 4:((300,954,835,1038),(382,1064,744,1129),(930,817,1135,1028)),
 5:((326,923,822,1017),(408,1045,784,1108),(940,809,1120,1000)),
 6:((408,886,851,963),(486,979,851,1047),(933,877,1127,1062)),
 7:((315,950,824,1030),(389,1054,754,1122),(936,844,1126,1053)),
 8:((343,950,866,1037),(411,1060,786,1127),(946,858,1131,1034)),
 9:((418,942,900,1033),(492,1061,882,1131),(956,717,1133,909)),
10:((320,934,808,1018),(394,1044,771,1120),(939,801,1139,1001))
}
def text(draw,value,box,color):
    value=value.strip().upper()
    if not value:return
    L,T,R,B=box
    for size in range(58,15,-1):
        font=ImageFont.truetype(FONT,size)
        a,b,c,d=draw.textbbox((0,0),value,font=font)
        if c-a<R-L-14 and d-b<B-T-12:break
    else:raise RuntimeError("TEXT_NOT_FITTING_"+value)
    draw.text(((L+R-(c-a))/2-a,(T+B-(d-b))/2-b),value,font=font,fill=color)
def compose(source,num,name,item):
    im=source.convert("RGB").copy();d=ImageDraw.Draw(im)
    namebox,itembox,qbox=BOXES[num]
    d.rounded_rectangle(namebox,radius=23,fill=(250,252,255))
    d.rounded_rectangle(itembox,radius=18,fill=(255,218,74))
    text(d,name,namebox,(17,46,115))
    text(d,item,itembox,(17,46,115))
    L,T,R,B=qbox; url=f"https://example.com/scanback-qa/SPACE-{num:02d}"
    qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=4,box_size=1)
    qr.add_data(url);qr.make(fit=True)
    m=np.asarray(qr.get_matrix(),dtype=np.uint8)
    s=min(R-L,B-T)-8
    qi=Image.fromarray(np.where(m,0,255).astype("uint8"),"L").resize((s,s),Image.Resampling.NEAREST).convert("RGB")
    d.rounded_rectangle(qbox,radius=5,fill=(255,255,255))
    x=L+(R-L-s)//2;y=T+(B-T-s)//2
    im.paste(qi,(x,y))
    decoded,_,_=cv2.QRCodeDetector().detectAndDecode(np.asarray(im.crop((x,y,x+s,y+s))))
    if decoded!=url:raise RuntimeError("SAMPLE_PNG_QR_FAILED")
    return im,(x,y,x+s,y+s),url
def a4(img,path,qrbox,url):
    p=canvas.Canvas(str(path),pagesize=(210*mm,297*mm))
    b=io.BytesIO();img.save(b,"PNG");b.seek(0)
    x=(210-97)*mm/2;y=(297-97)*mm/2
    p.drawImage(ImageReader(b),x,y,97*mm,97*mm)
    p.setFont("Helvetica",8)
    p.drawCentredString(105*mm,283*mm,"SCANBACK SPACE | APPROVED VISUAL REFERENCE | QA ONLY")
    p.drawCentredString(105*mm,18*mm,"SAMPLE QR ONLY | PRINT, CHECKOUT, DISPATCH BLOCKED")
    p.save()
    doc=fitz.open(path);page=doc[0];L,T,R,B=qrbox
    clip=fitz.Rect(x+(L-8)/1254*97*mm,297*mm-(y+(1254-T+8)/1254*97*mm),x+(R+8)/1254*97*mm,297*mm-(y+(1254-B-8)/1254*97*mm))
    pix=page.get_pixmap(matrix=fitz.Matrix(300/72,300/72),clip=clip,alpha=False)
    ar=np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width,pix.n)[:,:,:3]
    value,_,_=cv2.QRCodeDetector().detectAndDecode(ar)
    if value!=url:raise RuntimeError("SAMPLE_PDF_QR_FAILED")
def main():
    manifest=json.loads(MANIFEST.read_text())
    OUT.mkdir(parents=True,exist_ok=True)
    reports=[]
    for item in manifest["designs"]:
        i=int(item["id"][-2:])
        path=REF/item["file"]
        if not path.is_file():raise RuntimeError(f"APPROVED_BINARY_MISSING: {path}; DO NOT USE OLD GENERIC COMPOSITE")
        data=path.read_bytes()
        if hashlib.sha256(data).hexdigest()!=item["sha256"]:raise RuntimeError(item["id"]+"_APPROVED_REFERENCE_SHA_MISMATCH")
        original=Image.open(path).convert("RGBA")
        if original.size!=(1254,1254):raise RuntimeError("REFERENCE_DIMENSIONS_MISMATCH")
        cases=[]
        for name,description in [("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),("ZOE",""),("AARAV","Toy Box")]:
            proof,box,url=compose(original,i,name,description)
            proof.save(OUT/f"SPACE-{i:02d}_{name}_QA.png")
            entry={"name":name,"item":description,"sample_qr_png_pass":True,"text_fit":True}
            if name=="MIRA":
                a4(proof,OUT/f"SPACE-{i:02d}_97mm_A4_QA.pdf",box,url)
                entry["sample_qr_a4_pass"]=True
            cases.append(entry)
        report={"id":item["id"],"approved_reference_sha256":item["sha256"],"original_visual_pixels_preserved_except_fields":True,"approved_historical_generator_recovered":False,"sample_qr_only":True,"cases":cases,"visual_overlay_review_pending":True,"diecut_printer_approved":False,"commercial_print_approved":False,"dispatch_allowed":False}
        (OUT/f"SPACE-{i:02d}_QA_REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
        reports.append(report)
    (OUT/"BATCH_REPORT.json").write_text(json.dumps(reports,indent=2)+"\n")
    print(f"PASS {len(reports)}/10 EXACT APPROVED VISUAL REFERENCES, 40 PNG QR + 10 PDF QR TESTS. NO COMMERCIAL APPROVAL.")
if __name__=="__main__":main()
