#!/usr/bin/env python3
"""DINO-02/03: object-focused single-piece die-cut review, NOT cutter approval.

Uses manually calibrated subject-safe polygons around the actual approved
source illustration. These polygons are conservative, NOT automated
subject segmentation or verified original V6.15 historic cut geometry.

Visible V6.15 lower panels remain fully supported (header, badge, name,
item, QR, foliage) with a bridged one-piece sticker. Outputs isolated review
mask, overlay and physical-scale SVG on a padded canvas. Fail closed for
key anatomy landmarks and required controls outside safe stock.
"""
from __future__ import annotations
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
import cv2

# Coordinate basis = 1122x1282 compact V6.15 output: full 4:3 image y=33..875.
W=1122
JOIN=875
CUT=995
SOURCE_SHIFT=CUT-JOIN
MM_WIDTH=97.0
PAD=38
OFFSET_MM=1.5
PX_PER_MM=W/MM_WIDTH

# Hand-calibrated silhouettes for approved green/purple/orange catalog art.
# Substantial head, horn, back-plate, paws and tail landmark clearance is
# intentionally retained. These contours do not assert precise segmentation.
SUBJECTS={
    "DINO-02":{
        "polygon":[
          (102,358),(145,310),(178,367),(225,402),(249,365),
          (277,315),(271,274),(302,248),(290,218),(315,180),
          (353,165),(373,128),(421,139),(451,96),(475,55),
          (515,81),(554,69),(598,32),(633,75),(670,120),
          (701,108),(733,134),(746,178),(773,213),(797,203),
          (813,238),(842,207),(873,196),(895,226),(892,288),
          (874,333),(865,391),(854,453),(829,523),(800,579),
          (767,629),(748,677),(725,723),(709,764),(664,786),
          (600,810),(520,814),(447,803),(386,796),(335,782),
          (283,752),(229,725),(183,680),(149,624),(127,554),
          (108,482),(89,412)
        ],
        "anatomy_px":{
          "top_horn":(625,74),"right_horn":(853,249),
          "frill":(367,215),"face":(654,423),
          "tail_tip":(135,384),"left_paw":(190,688),
          "front_paw":(532,740)
        }
    },
    "DINO-03":{
        "polygon":[
          (67,357),(88,332),(114,327),(148,395),(179,407),
          (204,389),(242,391),(266,350),(296,318),(310,288),
          (347,276),(364,233),(404,234),(419,194),(445,187),
          (463,136),(488,142),(522,108),(549,83),(585,24),
          (611,91),(632,129),(665,99),(705,138),(737,169),
          (763,205),(800,202),(820,268),(843,304),(865,325),
          (880,388),(867,463),(843,525),(821,586),(795,642),
          (769,687),(734,736),(686,780),(648,801),(583,813),
          (518,814),(440,802),(353,785),(302,752),(247,721),
          (203,688),(154,637),(118,590),(91,512),(73,445)
        ],
        "anatomy_px":{
          "highest_plate":(566,94),"rear_plate":(360,250),
          "snout":(816,426),"tail_tip":(89,356),
          "front_paw":(586,730),"rear_paw":(349,691),
          "head":(698,367)
        }
    }
}

def build_subject_mask(design,size):
    if design not in SUBJECTS:
        raise ValueError('Unknown approved subject profile '+str(design))
    w,h=size
    if w!=W or h<=JOIN:
        raise ValueError(f'Unexpected art canvas {size}, expected width {W}')
    im=Image.new("L",(w,h),0)
    ImageDraw.Draw(im).polygon(SUBJECTS[design]['polygon'],fill=255)
    mask=np.asarray(im).copy()
    # Smooth pixel stair steps without collapsing the thin tail or horns.
    sm=cv2.GaussianBlur(mask,(0,0),11.0)
    return np.uint8(sm>=112)*255

def connected_stock_mask(preview,subject,required_boxes):
    w,h=preview.size
    if w!=W:raise ValueError('Incorrect layout width')
    full=np.asarray(preview.getchannel("A"))
    lower=np.zeros((h,w),dtype=np.uint8)
    # The lower region's decorative approved alpha supplies the badge, all
    # illustrated leaves, header, nameplate, item and actual QR frame.
    lower[JOIN:]=np.uint8(full[JOIN:]>35)*255
    # Bridge intentionally behind ribbon/header, no loose disconnected star.
    bridge=Image.new("L",(w,h),0)
    # Elliptical shoulder creates a naturally tapered join, instead of a
    # square ledge beside the feet/tail. Utility plate is separately intact.
    ImageDraw.Draw(bridge).ellipse(
        (155,JOIN-138,W-155,JOIN+154),fill=255)
    lower=np.maximum(lower,np.asarray(bridge))
    # Note: bridge starts in upper image, so allow 50px of union.
    upper=subject.copy()
    combined=np.maximum(upper,lower)
    # Include EVERY required control panel using actual producer bounds rather
    # than text-ink alone. QR quiet zone should not be trimmed.
    for k,box in required_boxes.items():
        x0,y0,x1,y1=map(int,box)
        if not(0<=x0<x1<w and 0<=y0<y1<h):
            raise ValueError('Invalid required '+k+' control bounds: '+str(box))
        cv2.rectangle(combined,(x0-8,y0-8),(x1+8,y1+8),255,-1)
    # Smooth 8px bridges; must remain a SINGLE connected sticker.
    combined=cv2.morphologyEx(combined,cv2.MORPH_CLOSE,
        cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19)))
    combined=np.uint8(cv2.GaussianBlur(combined,(0,0),14.0)>108)*255
    count,labels,stats,_=cv2.connectedComponentsWithStats(combined,8)
    if count<2:raise RuntimeError('Empty die-cut mask')
    largest=1+int(np.argmax(stats[1:,4]))
    largest_mask=np.uint8(labels==largest)*255
    # Small ornaments outside largest connected region must be added to
    # stock by a structural connector, not silently deleted.
    extras=sum(int(stats[i,4]) for i in range(1,count) if i!=largest)
    if extras>100:
        raise RuntimeError('DISCONNECTED_ARTWORK: '+str(extras)+' pixels')
    return largest_mask

def make(design,preview,out,required_boxes):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    if design not in SUBJECTS:raise ValueError(design)
    w,h=preview.size
    subject=build_subject_mask(design,(w,h))
    stock=connected_stock_mask(preview,subject,required_boxes)
    # Ensure explicitly grounded anatomy landmarks remain inside the art.
    anatomy={}
    for name,(x,y) in SUBJECTS[design]['anatomy_px'].items():
        inside=bool(stock[y,x]>0)
        anatomy[name]=inside
        if not inside:raise RuntimeError('SUBJECT_CLIPPED_'+name.upper())
    # Add a proposal white keyline/cut offset and a separate plot margin
    # so the external vector is not sliced off by an image canvas boundary.
    offset_px=round(PX_PER_MM*OFFSET_MM)
    padded=cv2.copyMakeBorder(stock,PAD,PAD,PAD,PAD,cv2.BORDER_CONSTANT,value=0)
    kernel=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,
                                     (2*offset_px+1,2*offset_px+1))
    cut=cv2.dilate(padded,kernel)
    ct,_=cv2.findContours(cut,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    if len(ct)!=1:
        raise RuntimeError('CUT_PATH_NOT_SINGLE_CONNECTED_PIECE '+str(len(ct)))
    outline=cv2.approxPolyDP(ct[0],1.25,True).reshape(-1,2)
    # Keep safety checks in model pixels; QR/names must be visibly separated
    # from the cut, and QR white zone must remain intact.
    dist=cv2.distanceTransform(cut,cv2.DIST_L2,cv2.DIST_MASK_PRECISE)
    clearances={}
    for k,b in required_boxes.items():
        x0,y0,x1,y1=map(int,b)
        points=[(x0+PAD,y0+PAD),(x1+PAD,y0+PAD),
                (x0+PAD,y1+PAD),(x1+PAD,y1+PAD)]
        m=min(float(dist[y,x]) for x,y in points)
        mm=round(m/PX_PER_MM,3)
        clearances[k]=mm
        if mm<1.5:
            raise RuntimeError('CUTLINE_TOO_CLOSE_'+k.upper()+': '+str(mm))
    # Render the actual review cut as one white-backed material piece.
    # The cutline is a separate magenta QA overlay, not printed on material.
    src=preview.convert("RGBA")
    material=Image.new("RGBA",(w+PAD*2,h+PAD*2),(255,255,255,0))
    white_stock=np.zeros((h+PAD*2,w+PAD*2,4),dtype=np.uint8)
    white_stock[:,:,:3]=255
    white_stock[:,:,3]=cut
    material=Image.fromarray(white_stock,"RGBA")
    material.alpha_composite(src,(PAD,PAD))
    # Apply the actual proposed cut mask AFTER compositing. Without this,
    # the source's original alpha would leave rectangular scenery visible,
    # making the cut-preview dishonest.
    data=np.asarray(material).copy()
    data[:,:,3]=np.minimum(data[:,:,3],cut)
    material=Image.fromarray(data,"RGBA")
    material.save(out/"OBJECT_FOCUSED_TRIM_PREVIEW.png")
    overlay=material.copy()
    d=ImageDraw.Draw(overlay)
    line=[(int(x),int(y)) for x,y in outline]
    d.line(line+[line[0]],fill="#FF00CC",width=4,joint="curve")
    overlay.save(out/"OBJECT_FOCUSED_DIECUT_OVERLAY.png")
    # A4 proof with realistic white-keyline sticker, separated from magenta QA.
    from reportlab.pdfgen import canvas
    from reportlab.lib.utils import ImageReader
    from reportlab.lib.units import mm
    import io
    page=canvas.Canvas(str(out/"OBJECT_FOCUSED_A4_DIECUT_QA.pdf"),
                       pagesize=(210*mm,297*mm))
    page.setTitle(f"{design} object-focused die-cut review only")
    physical_width=97.0
    physical_height=physical_width*(h+2*PAD)/(w+2*PAD)
    buf=io.BytesIO()
    material.save(buf,format="PNG");buf.seek(0)
    page.drawImage(ImageReader(buf),(210-physical_width)/2*mm,
                   (297-physical_height)/2*mm,
                   width=physical_width*mm,height=physical_height*mm,mask="auto")
    page.setFont("Helvetica-Bold",9)
    page.drawCentredString(105*mm,283*mm,
        f"{design} OBJECT-FOCUSED DIE-CUT | QA ONLY")
    page.setFont("Helvetica",8)
    page.drawCentredString(105*mm,19*mm,
        "SAMPLE QR | PROPOSED CUTLINE | NOT FOR DISPATCH")
    page.save()
    # Verify scannability from the actual trimmed A4 PDF, at 300 DPI,
    # rather than trusting only the PNG QR generated upstream.
    import fitz
    scan=fitz.open(out/"OBJECT_FOCUSED_A4_DIECUT_QA.pdf")
    page0=scan[0]
    qr=required_boxes["qr"]
    image_box=page0.get_image_info()[0]["bbox"]
    x0,y0,x1,y1=image_box
    mapping=(x1-x0)/(w+PAD*2)
    cutbox=fitz.Rect(x0+(qr[0]+PAD-5)*mapping,
                     y0+(qr[1]+PAD-5)*mapping,
                     x0+(qr[2]+PAD+5)*mapping,
                     y0+(qr[3]+PAD+5)*mapping)
    bmp=page0.get_pixmap(matrix=fitz.Matrix(300/72,300/72),
                         clip=cutbox,alpha=False)
    raw=np.frombuffer(bmp.samples,dtype=np.uint8).reshape(
         bmp.height,bmp.width,bmp.n)
    decoded,_,_=cv2.QRCodeDetector().detectAndDecode(
         cv2.cvtColor(raw[:,:,:3],cv2.COLOR_RGB2GRAY))
    if not decoded.startswith("https://example.com/scanback-qa/"):
        raise RuntimeError("CUT_PROOF_QR_SCAN_FAILED")
    path=" ".join(f"{x},{y}" for x,y in line)
    width_mm=(w+PAD*2)/PX_PER_MM
    height_mm=(h+PAD*2)/PX_PER_MM
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width_mm:.4f}mm" '
         f'height="{height_mm:.4f}mm" viewBox="0 0 {w+2*PAD} {h+2*PAD}">'
         f'<title>{design} OBJECT-FOCUSED CUT REVIEW ONLY - NOT PRINT APPROVED</title>'
         f'<polygon points="{path}" fill="none" stroke="#ff00cc" stroke-width="2"/>'
         '</svg>')
    (out/"OBJECT_FOCUSED_DIECUT_REVIEW_ONLY.svg").write_text(svg,encoding="utf-8")
    return {
      "style":"hand-traced character silhouette with connected V6.15 label stock",
      "outline_method":"approved-artwork-specific manually calibrated trace; not pixel-perfect segmentation",
      "source_artwork_cropped":False,
      "diecut_contour_vertices":len(line),
      "single_connected_stock":True,
      "post_trim_a4_qr_scan_pass":True,
      "sample_qr_url":decoded,
      "nominal_cut_offset_mm":OFFSET_MM,
      "required_panel_minimum_corner_clearance_mm":clearances,
      "anatomical_landmark_checks":anatomy,
      "original_v615_historical_diecut_certified":False,
      "supplier_diecut_approved":False,
      "visual_approval_pending":True,
      "commercial_print_approved":False
    }
