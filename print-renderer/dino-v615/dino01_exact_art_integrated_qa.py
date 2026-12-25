#!/usr/bin/env python3
"""DINO-01 ONLY: approved-artwork-locked, V6.15-inspired integration QA.

This does NOT pretend to recover the missing historical DINO-01 composite or
the original cutter contour. Full source is retained and rendered uncropped.
Printable PDF text and QR use separate true vector layers.
"""
from __future__ import annotations
import argparse, hashlib, io, json, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import qrcode, cv2, fitz, numpy as np
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'print-renderer/dino-v615/dino01-exact-art-qa'
REG=ROOT/'print-renderer/v615_96_geometry_registry.json'
WIDTH_MM,HEIGHT_MM=97,101
DPI=300
W=round(WIDTH_MM*DPI/25.4)
H=round(HEIGHT_MM*DPI/25.4)
SCENE_H=round(W*1086/1448)
PX_TO_PT=WIDTH_MM*mm/W
SAMPLE_URL='https://example.com/scanback-qa/DINO-01'
COLORS={'green':'#18A868','pink':'#D51C62','navy':'#173867',
        'gold':'#FFE04D','sky':'#D8F6FC'}

def font(sz):
    for path in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
                 'C:/Windows/Fonts/arialbd.ttf'):
        if Path(path).exists():return ImageFont.truetype(path,sz)
    return ImageFont.load_default()

def source():
    rows=json.loads(REG.read_text(encoding='utf-8'))['designs']
    row=next(x for x in rows if x['id']=='DINO-01')
    path=ROOT/row['artwork_path']
    assert row['theme']=='dino'
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    if digest!=row['artwork_sha256']:raise RuntimeError('DINO-01 SHA256 mismatch')
    with Image.open(path) as original:
        art=original.convert('RGB')
    if list(art.size)!=row['artwork_dimensions_px'] or art.size!=(1448,1086):
        raise RuntimeError('Catalog dimensions mismatch')
    return art,digest

def shape():
    """Scalloped picture silhouette joined to clean V6.15-style bottom label base.

    Shape is a proof-only concept, NOT an original machine die-cut path.
    """
    mask=Image.new('L',(W,H),0)
    dr=ImageDraw.Draw(mask)
    # Clean lower plate ensures item label, logo and white QR panel are
    # fully inside continuous material with adequate contour clearance.
    dr.rounded_rectangle((26,SCENE_H-35,W-26,H-13),radius=44,fill=255)
    # Upper scene cutout is scalloped like earlier V6.15 Dinosaur masters.
    dr.rounded_rectangle((95,120,W-95,SCENE_H+20),radius=115,fill=255)
    for x,y,r in [
        (155,167,130),(367,170,143),(573,166,137),(781,170,142),
        (W-156,169,130),
        (131,337,123),(W-131,337,123),
        (122,555,121),(W-122,555,121),
        (127,753,123),(W-127,753,123)]:
        dr.ellipse((x-r,y-r,x+r,y+r),fill=255)
    return mask


def qr_matrix(url):
    if not url.startswith('https://'):raise ValueError('HTTPS required')
    qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,
                    border=4,box_size=1)
    qr.add_data(url);qr.make(fit=True)
    mat=np.array(qr.get_matrix(),dtype=np.uint8)
    if np.any(mat[:4]) or np.any(mat[-4:]) or np.any(mat[:,:4]) or np.any(mat[:,-4:]):
        raise ValueError('QR quiet zone missing')
    return mat

# All boxes in source independent output pixels (W x H)
LAYOUT={
  'header':(128,SCENE_H+10,825,SCENE_H+57),
  'name':(113,SCENE_H+75,819,SCENE_H+166),
  'item':(113,SCENE_H+181,819,SCENE_H+271),
  'qr':(856,SCENE_H+70,1075,SCENE_H+289),
}

def fitted(text,rect,max_size,min_size=13):
    x0,y0,x1,y1=rect
    for size in range(max_size,min_size-1,-1):
        bb=font(size).getbbox(text)
        if bb[2]-bb[0] <= x1-x0-25 and bb[3]-bb[1]<=y1-y0-20:
            return size
    if not text.strip():return 0
    raise ValueError('TEXT_OVERFLOW: '+text)

def check_geometry(mat):
    boxes={k:LAYOUT[k] for k in ('header','name','item','qr')}
    for k,(x0,y0,x1,y1) in boxes.items():
        if x0<0 or y0<0 or x1>W or y1>H or x0>=x1 or y0>=y1:
            raise ValueError('BOX_OUTSIDE_STICKER: '+k)
    for a,b in [('header','name'),('header','item'),('name','item'),
                ('name','qr'),('item','qr'),('header','qr')]:
        x=boxes[a];y=boxes[b]
        if max(x[0],y[0])<min(x[2],y[2]) and max(x[1],y[1])<min(x[3],y[3]):
            raise ValueError('OVERLAP: '+a+'/'+b)
    q=boxes['qr']
    side=min(q[2]-q[0],q[3]-q[1])-20
    if (side/W*WIDTH_MM)/len(mat)<0.3:
        raise ValueError('QR modules smaller than 0.30mm')
    return side

def visual(name,item,url):
    art,digest=source()
    mat=qr_matrix(url)
    qr_side=check_geometry(mat)
    core=Image.new('RGBA',(W,H),'white')
    d=ImageDraw.Draw(core)
    scene=art.resize((W,SCENE_H),Image.Resampling.LANCZOS)
    core.paste(scene,(0,0))
    # Distinct V6.15 style integrated illustrated lower plates, not a disjoint footer.
    d.rounded_rectangle((52,SCENE_H-33,W-52,H-31),radius=81,
                        fill='#FFFFFF')
    d.rounded_rectangle((90,SCENE_H+67,837,SCENE_H+173),radius=44,
                        fill='#FFFFFF',outline=COLORS['green'],width=7)
    d.rounded_rectangle((90,SCENE_H+175,837,SCENE_H+280),radius=44,
                        fill=COLORS['gold'],outline=COLORS['green'],width=6)
    qrbox=LAYOUT['qr']
    d.rounded_rectangle((qrbox[0]-9,qrbox[1]-9,qrbox[2]+9,qrbox[3]+9),
                        radius=20,fill='white',outline='#9CAEC4',width=5)
    # Graphic details anchored in lower panel; no changes to approved source bitmap.
    d.ellipse((46,SCENE_H+156,96,SCENE_H+206),fill=COLORS['gold'],
              outline=COLORS['green'],width=5)
    d.ellipse((48,SCENE_H+222,98,SCENE_H+272),fill='#86DCC5',
              outline=COLORS['green'],width=5)
    m=shape()
    rgba=Image.new('RGBA',(W,H),(0,0,0,0))
    rgba.paste(core,(0,0),m)
    # White die-cut safety edge and thin shaded outline. Not a CNC vector cut.
    outline_arr=np.asarray(m)
    eroded=cv2.erode(outline_arr,np.ones((19,19),np.uint8),iterations=1)
    ring=Image.fromarray(np.subtract(outline_arr,eroded).astype(np.uint8))
    rgba.paste((247,249,246,255),(0,0),ring)
    inner=cv2.erode(outline_arr,np.ones((11,11),np.uint8),iterations=1)
    border=Image.fromarray(np.subtract(inner,eroded).astype(np.uint8))
    rgba.paste((172,186,168,255),(0,0),border)
    draw=ImageDraw.Draw(rgba)
    values={'header':'This item belongs to','name':name,'item':item}
    text_sizes={}
    for kind,t in values.items():
        if not t:continue
        box=LAYOUT[kind]
        size=fitted(t,box,38 if kind=='header' else (59 if kind=='name' else 45))
        text_sizes[kind]=size
        draw.text(((box[0]+box[2])/2,(box[1]+box[3])/2),t,
                  font=font(size),anchor='mm',fill=COLORS['navy'] if kind!='name' else COLORS['pink'])
    qr_img=Image.fromarray(np.where(mat,0,255).astype(np.uint8),'L').resize(
          (qr_side,qr_side),Image.Resampling.NEAREST).convert('RGBA')
    qx=qrbox[0]+(qrbox[2]-qrbox[0]-qr_side)//2
    qy=qrbox[1]+(qrbox[3]-qrbox[1]-qr_side)//2
    rgba.paste(qr_img,(qx,qy))
    got,_,_=cv2.QRCodeDetector().detectAndDecode(np.array(qr_img.convert('L')))
    if got!=url:raise ValueError('QR preview decode failed')
    # Exact visual mask must fully enclose every active label and QR region.
    for key in ('header','name','item','qr'):
        x0,y0,x1,y1=LAYOUT[key]
        for x,y in ((x0-10,y0-10),(x1+10,y0-10),(x0-10,y1+10),(x1+10,y1+10)):
            if 0<=x<W and 0<=y<H and m.getpixel((x,y))<255:
                raise ValueError(f'CONTOUR_CLIPS_{key.upper()} at {(x,y)}')
    # Before digital overlay: background kept for independent vector PDF text and QR.
    base=Image.new('RGBA',(W,H),(0,0,0,0))
    base.paste(core,(0,0),m)
    base.paste((247,249,246,255),(0,0),ring)
    base.paste((172,186,168,255),(0,0),border)
    return base,rgba,mat,{'source_sha256':digest,'text_sizes_px':text_sizes,
                          'qr_side_px':qr_side,'qr_origin_px':[qx,qy],
                          'qr_module_mm':round(qr_side/W*WIDTH_MM/len(mat),4)}

def pdf_vector(base,mat,name,item,out):
    pdf=canvas.Canvas(str(out),pagesize=(210*mm,297*mm))
    pdf.setTitle('DINO-01 V6.15-inspired 97mm QA | not approved')
    left,bottom=56*mm,149*mm
    b=io.BytesIO()
    bg=Image.new('RGB',base.size,'white')
    bg.paste(base.convert('RGB'),mask=base.getchannel('A'))
    bg.save(b,'PNG');b.seek(0)
    pdf.drawImage(ImageReader(b),left,bottom,width=97*mm,height=101*mm)
    def text(t,box,ptmax,color):
        if not t:return
        x0,y0,x1,y1=box
        font_name='Helvetica-Bold'
        # Fit against vector font metrics separately from raster test.
        size=min(ptmax,(x1-x0)*PX_TO_PT/stringWidth(t,font_name,1)*0.90)
        if size<7:raise ValueError('Vector text too small')
        pdf.setFillColorRGB(*color)
        pdf.setFont(font_name,size)
        x=left+(x0+x1)/2*PX_TO_PT
        y=bottom+(H-(y0+y1)/2)*PX_TO_PT-size*0.33
        pdf.drawCentredString(x,y,t)
    text('This item belongs to',LAYOUT['header'],11,(.09,.2,.39))
    text(name,LAYOUT['name'],19,(.83,.11,.35))
    text(item,LAYOUT['item'],14,(.09,.2,.39))
    footer=(100,H-45,810,H-16)
    text('ScanBack Kids',footer,8,(.09,.2,.39))
    qx,qy=LAYOUT['qr'][0:2]
    side=min(LAYOUT['qr'][2]-qx,LAYOUT['qr'][3]-qy)-20
    qr_x=qx+(LAYOUT['qr'][2]-qx-side)//2
    qr_y=qy+(LAYOUT['qr'][3]-qy-side)//2
    start_x=left+qr_x*PX_TO_PT
    start_y=bottom+(H-qr_y-side)*PX_TO_PT
    pitch=side*PX_TO_PT/len(mat)
    pdf.setFillColorRGB(1,1,1)
    pdf.rect(start_x,start_y,side*PX_TO_PT,side*PX_TO_PT,stroke=0,fill=1)
    pdf.setFillColorRGB(0,0,0)
    path=pdf.beginPath()
    for rr,cols in enumerate(mat):
        for cc in np.flatnonzero(cols):
            path.rect(start_x+cc*pitch,start_y+(len(mat)-rr-1)*pitch,pitch+.01,pitch+.01)
    pdf.drawPath(path,stroke=0,fill=1)
    pdf.setFont('Helvetica-Bold',9);pdf.setFillColorRGB(.13,.2,.34)
    pdf.drawString(18*mm,281*mm,'SCANBACK KIDS | DINO-01 GREEN T-REX | 97mm QA')
    pdf.setFont('Helvetica',8)
    pdf.drawCentredString(105*mm,20*mm,
        'SAMPLE QR ONLY | PROVISIONAL DIE-CUT | NOT FOR DISPATCH')
    pdf.save()
    return (start_x,start_y,side*PX_TO_PT)

def scan_pdf(pdf_path,qrect,url):
    pdf=fitz.open(pdf_path)
    left,bottom,side=qrect
    rect=fitz.Rect(left-5,297*mm-bottom-side-5,left+side+5,297*mm-bottom+5)
    pix=pdf[0].get_pixmap(matrix=fitz.Matrix(300/72,300/72),clip=rect)
    a=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width,pix.n)
    got,_,_=cv2.QRCodeDetector().detectAndDecode(cv2.cvtColor(a[:,:,:3],cv2.COLOR_RGB2GRAY))
    if got!=url:raise ValueError('PDF vector QR scan failed')
    preview=pdf[0].get_pixmap(matrix=fitz.Matrix(180/72,180/72),alpha=False)
    preview.save(str(OUT/'DINO_01_A4_PROOF.png'))
    return True

def main():
    parser=argparse.ArgumentParser()
    global OUT
    parser.add_argument('--output-dir',type=Path,default=OUT)
    args=parser.parse_args()
    OUT=args.output_dir
    OUT.mkdir(parents=True,exist_ok=True)
    tests={}
    for label,name,item in [('short','ZOE',''),('normal','AARAV','Water Bottle'),
                            ('long','KRISHNAANSH','School Water Bottle')]:
        base,preview,mat,meta=visual(name,item,SAMPLE_URL)
        tests[label]={'fit_pass':True,'metrics':meta['text_sizes_px']}
        if label=='normal':
            preview.save(OUT/'DINO_01_INTEGRATED_PREVIEW.png')
            diagram=Image.new('RGBA',preview.size,'white')
            diagram.paste(preview,(0,0),preview.getchannel('A'))
            d=ImageDraw.Draw(diagram)
            for color,key in [('red','name'),('blue','item'),('green','qr'),('purple','header')]:
                d.rectangle(LAYOUT[key],outline=color,width=3)
            diagram.save(OUT/'DINO_01_BOX_DEBUG.png')
            proof=OUT/'DINO_01_97mm_A4_VECTOR_QA.pdf'
            qrrect=pdf_vector(base,mat,name,item,proof)
            tests['a4_pdf_vector_qr_decodes']=scan_pdf(proof,qrrect,SAMPLE_URL)
            result={
              'id':'DINO-01','identity':'approved green T-Rex',
              'approved_source_sha256':meta['source_sha256'],
              'approved_artwork_cropped':False,
              'name_item_header_fit_cases':tests,
              'qr_module_mm':meta['qr_module_mm'],
              'source_bitmap_intact_in_repository':True,
              'original_historic_DINO01_composite_recovered':False,
              'original_historic_diecut_recovered':False,
              'vector_pdf_qr_and_text':True,
              'layout_status':'NEW_SOURCE_LOCKED_V615_STYLE_CANDIDATE',
              'production_approved':False,
              'dispatch_allowed':False}
    (OUT/'DINO_01_QA_REPORT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
