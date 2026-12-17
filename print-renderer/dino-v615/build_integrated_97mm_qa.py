#!/usr/bin/env python3
"""ScanBack V6.15 Dinosaur 01–10: source-locked integrated 97mm QA proofs.

Never promotes catalog registry, payments, printing or dispatch. Uses ORIGINAL
catalog illustration bit-for-bit (SHA256), without AI repainting or crop.
Generates separate vector editable text and QR layers in PDF; a provisional
single connected shaped backing panel is NOT an approved machine diecut.
"""
from __future__ import annotations
import argparse, hashlib, io, json, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import numpy as np, cv2, qrcode, fitz
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib.units import mm

ROOT=Path(__file__).resolve().parents[2]
REGISTRY=ROOT/'print-renderer/v615_96_geometry_registry.json'
OUT=ROOT/'print-renderer/dino-v615/integrated-97mm-qa-output'
DPI=300
SCALE=DPI/25.4
W_MM,H_MM=97,101
W,H=round(W_MM*SCALE),round(H_MM*SCALE)
# Scene remains full 4:3 illustration, no crop. Scale uniformly to width.
SCENE_H=round(W*1086/1448)
FONT_CANDIDATES=['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
                 'C:/Windows/Fonts/arialbd.ttf']
REVIEW_STATUS='VISUAL_QA_CANDIDATE_NOT_ORIGINAL_APPROVED_COMPOSITE'
COLORS=['#0AA875','#AF4EDB','#F5A623','#3588E8','#D94327','#268BBF',
        '#E85097','#FFA51E','#23A7B4','#17A65A']

def src_row(idx):
    records=json.loads(REGISTRY.read_text(encoding='utf-8'))['designs']
    matches=[r for r in records if r['id']==f'DINO-{idx:02d}']
    if len(matches)!=1:raise ValueError(f'Missing or duplicated DINO-{idx:02d}')
    r=matches[0]
    if r['theme']!='dino':raise ValueError('Theme mismatch')
    p=ROOT/r['artwork_path']
    if not p.is_file():raise FileNotFoundError(p)
    sha=hashlib.sha256(p.read_bytes()).hexdigest()
    if sha!=r['artwork_sha256']:raise ValueError(f"{r['id']}: immutable source checksum mismatch")
    with Image.open(p) as im: art=im.convert('RGB')
    if list(art.size)!=r['artwork_dimensions_px']:raise ValueError('Source dimensions mismatch')
    if art.size!=(1448,1086):raise ValueError('Unexpected catalog source dimensions')
    return r,art,sha

def font(size):
    for p in FONT_CANDIDATES:
        if Path(p).exists():return ImageFont.truetype(p,size)
    return ImageFont.load_default()

def text_fit(text,max_width,max_height,max_px=72,min_px=18):
    text=text.strip()
    if not text:return {'empty':True,'fits':True,'size':0,'width':0,'height':0}
    for sz in range(max_px,min_px-1,-1):
        f=font(sz)
        bb=f.getbbox(text)
        width,height=bb[2]-bb[0],bb[3]-bb[1]
        if width<=max_width-18 and height<=max_height-14:
            return {'empty':False,'fits':True,'size':sz,'width':width,'height':height}
    raise ValueError('TEXT_OVERFLOW: '+text)

def qr_data(url):
    if not url.startswith('https://'):raise ValueError('Require HTTPS QR URL')
    q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=4,box_size=1)
    q.add_data(url);q.make(fit=True)
    mat=np.array(q.get_matrix(),dtype=np.uint8)
    # White four-module quiet zone within the panel, not outside.
    assert not mat[:4,:].any() and not mat[-4:,:].any()
    assert not mat[:,:4].any() and not mat[:,-4:].any()
    qr_px=round(17.5*SCALE)
    if qr_px/len(mat)<3:raise ValueError('QR_TOO_DENSE')
    rgb=np.where(mat,0,255).astype(np.uint8)
    img=Image.fromarray(rgb,'L').resize((qr_px,qr_px),Image.Resampling.NEAREST)
    read,_,_=cv2.QRCodeDetector().detectAndDecode(np.asarray(img))
    if read!=url:raise ValueError('QR_SOURCE_SCAN_FAILED')
    return img.convert('RGB'),mat

def make(ident,art,sha,name,item,url,paint_overlays=True):
    index=int(ident[-2:])
    accent=COLORS[index-1]
    # Full original 4:3 art occupies complete scene rectangle.
    image=art.resize((W,SCENE_H),Image.Resampling.LANCZOS)
    panel_top=SCENE_H-10
    # One connected, lightly scalloped sticker silhouette around scene+label.
    # This mask is only an aesthetic QA cut concept; NO vendor-ready vector path.
    master=Image.new('RGBA',(W,H),(0,0,0,0))
    mask=Image.new('L',(W,H),0); md=ImageDraw.Draw(mask)
    md.rounded_rectangle((7,5,W-8,H-7),radius=55,fill=255)
    # soft integrated tabs joining the QR/name/item plate area
    md.ellipse((0,SCENE_H-80,110,SCENE_H+40),fill=255)
    md.ellipse((W-108,SCENE_H-80,W,SCENE_H+40),fill=255)
    base=Image.new('RGBA',(W,H),'white')
    base.paste(image,(0,0))
    d=ImageDraw.Draw(base)
    # All source art pixels above the lower panel remain untouched geometrically.
    # Panel is a connected visually V6.15-inspired section, not a free-floating footer.
    d.rounded_rectangle((15,panel_top,W-15,H-12),radius=60,fill='#FFFFFF',outline=accent,width=9)
    d.rounded_rectangle((95,SCENE_H+58,W-285,SCENE_H+153),radius=45,
                        fill='#FFFFFF',outline=accent,width=7)
    d.rounded_rectangle((95,SCENE_H+160,W-285,H-35),radius=40,
                        fill='#FFE54C',outline=accent,width=5)
    qr_side=round(17.5*SCALE)
    qx=W-qr_side-37
    qy=SCENE_H+73
    d.rounded_rectangle((qx-12,qy-12,qx+qr_side+12,qy+qr_side+12),radius=18,
                        fill='#FFFFFF',outline='#A8C0D5',width=5)
    # Name and item are applied separately by print adapter; below only QR raster.
    qimage,mat=qr_data(url)
    if paint_overlays:base.paste(qimage,(qx,qy))
    master.paste(base,(0,0),mask)
    # Visual preview with text, but source image is always the original illustration.
    draw=ImageDraw.Draw(master)
    header='This item belongs to'
    hx0,hx1=120,W-295
    header_y=SCENE_H+7
    hf=text_fit(header,hx1-hx0,48,44,21)
    if paint_overlays:draw.text(((hx0+hx1)/2,header_y),header,font=font(hf['size']),
              anchor='mt',fill='#153A69')
    name_box=[115,SCENE_H+75,W-301,SCENE_H+143]
    item_box=[115,SCENE_H+177,W-301,H-48]
    nfit=text_fit(name,name_box[2]-name_box[0],name_box[3]-name_box[1],70,18)
    if paint_overlays and not nfit['empty']:
        draw.text(((name_box[0]+name_box[2])/2,(name_box[1]+name_box[3])/2),
                  name,font=font(nfit['size']),anchor='mm',fill='#E3235B')
    ifit=text_fit(item,item_box[2]-item_box[0],item_box[3]-item_box[1],48,17)
    if paint_overlays and not ifit['empty']:
        draw.text(((item_box[0]+item_box[2])/2,(item_box[1]+item_box[3])/2),
                  item,font=font(ifit['size']),anchor='mm',fill='#173D83')
    # Technical bounds validation. QR must be disjoint from editable label zones.
    assert name_box[2]+8 < qx-12
    assert item_box[2]+8 < qx-12
    assert qx+qr_side+12<W
    # Preserve the 4:3 original as an independent unmodified source in repository.
    rec={'id':ident,'name_text':name,'item_text':item,'catalog_sha256':sha,'source_illustration':[1448,1086],
         'source_geometry':'FULL_IMAGE_NO_CROP','source_repainted':False,
         'provisional_integrated_panel':True,
         'name_fit':nfit,'item_fit':ifit,'header_fit':hf,
         'qr_url':url,'qr_modules':int(len(mat)),
         'qr_module_mm':round(17.5/len(mat),4),
         'qr_source_decodes':True,'qr_box_px':[qx,qy,qx+qr_side,qy+qr_side],
         'name_box_px':name_box,'item_box_px':item_box,
         'diecut':'PROVISIONAL_BITMAP_SILHOUETTE_NOT_VENDOR_VECTOR',
         'final_user_approved':False,'commercial_print_approved':False,
         'visual_status':REVIEW_STATUS}
    return master,rec

def pdf_from_cards(cards,out_path):
    # Vector PDF text and QR modules, with original source illustration
    # and blank decorative panel as one independent raster background.
    pdf=canvas.Canvas(str(out_path),pagesize=(210*mm,297*mm))
    pdf.setTitle('ScanBack Dino 01-10 97mm source-locked vector text QR QA only')
    positions=[(7,166),(106,166),(7,57),(106,57)]
    records=[]
    for start in range(0,len(cards),4):
        pdf.setFont('Helvetica-Bold',8)
        pdf.drawCentredString(105*mm,287*mm,'SCANBACK KIDS V6.15 - DINOSAUR 97MM - QA ONLY')
        for i,(img,rec) in enumerate(cards[start:start+4]):
            x,y=positions[i]
            alpha=Image.new('RGB',img.size,'white')
            alpha.paste(img.convert('RGB'),mask=img.getchannel('A'))
            b=io.BytesIO();alpha.save(b,format='PNG');b.seek(0)
            pdf.drawImage(ImageReader(b),x*mm,y*mm,width=97*mm,height=101*mm)
            # Convert coordinates from 300dpi QA source pixel space to
            # actual A4 vector PDF points, maintaining the 97mm width.
            def to_pdf(px_x,px_y):
                return x*mm+px_x/W*97*mm, y*mm+(H-px_y)/H*101*mm
            def label(text,box,fit,color):
                if not text.strip():return
                x0,y0,x1,y1=box
                cx,cy=to_pdf((x0+x1)/2,(y0+y1)/2)
                size=min(18,max(5.5,fit['size']*97*mm/W))
                pdf.setFillColorRGB(*color)
                pdf.setFont('Helvetica-Bold',size)
                pdf.drawCentredString(cx,cy-size*0.34,text)
            header_y=SCENE_H+7
            label('This item belongs to',[120,header_y, W-295,header_y+40],
                  rec['header_fit'],(.08,.23,.41))
            label(rec['name_text'],rec['name_box_px'],
                  rec['name_fit'],(.89,.14,.36))
            label(rec['item_text'],rec['item_box_px'],
                  rec['item_fit'],(.09,.24,.51))
            # QR as selectable vector graphics; complete quiet zone included
            # INSIDE the original white illustrated QR area.
            qr_rgb,mat=qr_data(rec['qr_url'])
            x0,y0,x1,y1=rec['qr_box_px']
            left,bottom=to_pdf(x0,y1)
            side=(x1-x0)*97*mm/W
            pdf.setFillColorRGB(1,1,1)
            pdf.rect(left,bottom,side,side,stroke=0,fill=1)
            pdf.setFillColorRGB(0,0,0)
            pitch=side/len(mat)
            qr_path=pdf.beginPath()
            for r in range(len(mat)):
                for c in np.flatnonzero(mat[r]):
                    qr_path.rect(left+c*pitch,bottom+side-(r+1)*pitch,
                                 pitch+.005,pitch+.005)
            pdf.drawPath(qr_path,fill=1,stroke=0)
            records.append({'id':rec['id'],'page':start//4+1,
                            'qr_vector':True,'pdf_text_vector':True,
                            'qr_bounds_pdf_points':[left,bottom,side]})
        pdf.setFont('Helvetica',7)
        pdf.drawCentredString(105*mm,19*mm,
                              'SAMPLE QR ONLY | PROVISIONAL CONTOUR | NOT FOR DISPATCH')
        pdf.showPage()
    pdf.save()
    return records

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--output-dir',type=Path,default=OUT)
    p.add_argument('--name',default='AARAV')
    p.add_argument('--item',default='Water Bottle')
    p.add_argument('--urls-json',type=Path,default=None)
    args=p.parse_args()
    args.output_dir.mkdir(parents=True,exist_ok=True)
    urls=json.loads(args.urls_json.read_text()) if args.urls_json else {}
    cards=[];records=[]
    for i in range(1,11):
        row,art,sha=src_row(i)
        ident=row['id']
        url=urls.get(ident,f'https://example.com/scanback-qa/{ident}')
        pic,meta=make(ident,art,sha,args.name,args.item,url)
        pic.save(args.output_dir/f'{ident}_97mm_QA.png')
        pdfpic,_=make(ident,art,sha,args.name,args.item,url,paint_overlays=False)
        cards.append((pdfpic,meta));records.append(meta)
    layout=pdf_from_cards(cards,args.output_dir/'DINO_01_10_97mm_A4_QA_ONLY.pdf')
    doc=fitz.open(args.output_dir/'DINO_01_10_97mm_A4_QA_ONLY.pdf')
    renders=[]
    for page_idx,page in enumerate(doc):
        raster=page.get_pixmap(matrix=fitz.Matrix(130/72,130/72),alpha=False)
        path=args.output_dir/f'A4_PAGE_{page_idx+1}.png';raster.save(str(path))
        renders.append(str(path.name))
    tests={}
    for case,nam,item in [('short','ZOE',''),('long','KRISHNAANSH','School Water Bottle')]:
        count=0
        for i in range(1,11):
            row,art,sha=src_row(i)
            make(row['id'],art,sha,nam,item,
                 f'https://example.com/scanback-qa/{row["id"]}')
            count+=1
        tests[case]={'tested':count,'passed':True}
    report={'design_count':10,'catalog_source_hashes_pass':True,
            'source_illustrations_replaced':False,
            'pdf_vector_text_and_qr':True,
            'a4_pages':len(doc),'digital_source_qr_decode_pass':10,
            'text_scenarios':tests,
            'original_composite_identity_verified':False,
            'cut_contour_printer_approved':False,
            'commercial_print_approved':False,
            'layout_status':REVIEW_STATUS,
            'disclaimer':'Integrated composition is newly reconstructed for QA and not proven pixel-identical to historic V6.15 composition; no vendor cutting vectors.',
            'records':records,'pages':renders,'placement':layout}
    (args.output_dir/'DINO_01_10_97mm_QA_REPORT.json').write_text(
        json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ('records','placement')},indent=2))
if __name__=='__main__':main()
