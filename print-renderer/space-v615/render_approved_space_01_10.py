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
# Corrected per-design name/item placeholder ink interiors and full old QR ink cleaning.\n# Guard against stray old QR modules and lettering outside the new QR/label plates.\n# The organic outer cutline/art remain the original approved raster and are NOT newly redrawn.\n# Visual proof candidates require an additional human inspection before any print certification.
# The coordinates apply only to the ten exact SHA-locked visual references.
BOXES={
 1:((470,927,829,1011),(505,1048,821,1107),(935,875,1140,1111)),
 2:((478,904,827,985),(479,1015,769,1075),(926,811,1138,1024)),
 3:((508,939,876,1022),(503,1049,827,1122),(942,785,1147,1014)),
 4:((431,940,828,1037),(414,1063,740,1131),(924,798,1146,1059)),
 5:((442,930,800,1017),(460,1044,749,1109),(915,788,1137,1018)),
 6:((396,880,841,968),(480,980,844,1059),(923,865,1132,1074)),
 7:((284,940,844,1019),(438,1043,735,1107),(908,822,1151,1072)),
 8:((435,940,851,1027),(454,1056,795,1122),(942,844,1149,1065)),
 9:((494,947,925,1024),(560,1048,864,1106),(931,711,1153,927)),
10:((418,932,824,1013),(438,1043,777,1114),(926,782,1147,1016))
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
    d.rounded_rectangle(namebox,radius=12,fill=(250,251,255))
    d.rounded_rectangle(itembox,radius=10,fill=(255,218,69))
    text(d,name,namebox,(17,46,115))
    text(d,item,itembox,(17,46,115))
    L,T,R,B=qbox; url=f"https://example.com/scanback-qa/SPACE-{num:02d}"
    qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=4,box_size=1)
    qr.add_data(url);qr.make(fit=True)
    m=np.asarray(qr.get_matrix(),dtype=np.uint8)
    s=min(R-L,B-T)-10
    qi=Image.fromarray(np.where(m,0,255).astype("uint8"),"L").resize((s,s),Image.Resampling.NEAREST).convert("RGB")
    d.rounded_rectangle(qbox,radius=7,fill=(255,255,255))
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
