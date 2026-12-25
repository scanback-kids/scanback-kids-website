#!/usr/bin/env python3
"""SPACE-01..20 review-only 3D source to compact V6.15 editable sticker proofs.
Source art SHA verified; historical Space V6.15 composites unavailable.
Never marks user visual, vendor print, real QR or dispatch approved.
"""
import argparse,hashlib,io,json,sys,math
from pathlib import Path
import cv2,numpy as np,fitz
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"print-renderer/dino-v615"))
import dino11_match_approved_v615_style as text_engine
from compact_source_locked_v615 import qa_outline,verify_a4_qr,pdf_proof
WIDTH,HEIGHT=1122,1282
CUT,JOIN=995,875
CFG=ROOT/"print-renderer/ScanBack_V6_15/batch_dino_11_20/public/assets/print-config/dino/11.json"
REGISTER=ROOT/"print-renderer/v615_96_geometry_registry.json"
OUT=ROOT/"print-renderer/space-v615/review-output"
FONT="DejaVuSans-Bold.ttf"

def static_template(cfg):
    """Fresh SPACE styling and authored plates: no dinosaur imagery copied.
    V6.15 blue name, yellow item and original 176px white QR geometry.
    Not represented as a recovered Space historical composite.
    """
    im=Image.new("RGBA",(1122,1402),(0,0,0,0))
    d=ImageDraw.Draw(im)
    # Outer panel: capsule meets landscape, continuous single diecut proposed.
    d.rounded_rectangle((42,988,1090,1394),radius=106,fill=(23,41,116,255),outline=(255,255,255,255),width=13)
    d.rounded_rectangle((64,1004,1070,1374),radius=93,fill=(43,75,163,255),outline=(133,214,249,255),width=8)
    # Small decorative orbs kept outside protected ink/QR fields.
    for x,y,r,color in [(119,1048,15,(255,219,105,255)),(101,1174,11,(243,184,255,255)),
                         (1060,1328,12,(255,217,91,255)),(140,1316,8,(144,223,255,255))]:
        d.ellipse((x-r,y-r,x+r,y+r),fill=color)
    # Original V6.15 name/item/QR safe ink bounds are retained exactly.
    d.rounded_rectangle((278,1033,839,1165),radius=56,fill=(252,251,255,255),outline=(87,200,253,255),width=13)
    d.rounded_rectangle((289,1155,830,1262),radius=45,fill=(255,221,103,255),outline=(255,255,245,255),width=10)
    d.rounded_rectangle((844,1050,1064,1270),radius=24,fill=(255,255,255,255),outline=(77,205,255,255),width=11)
    d.rounded_rectangle((860,1066,1048,1254),radius=9,fill=(255,255,255,255))
    # opaque header capsule for legibility before nameplate
    d.rounded_rectangle((335,982,786,1042),radius=24,fill=(255,255,255,255))
    return im

def render_scene(original,filled,meta):
    # Entire horizontal illustration visible, no cover crop or stretching.
    scene=original.convert("RGBA")
    size=(WIDTH,round(original.height*WIDTH/original.width))
    scene=scene.resize(size,Image.Resampling.LANCZOS)
    sx=(WIDTH-size[0])//2
    sy=64
    # One dark space-themed silhouette physically bridges landscape and lower
    # information panel; the prior gap read as two separate stickers.
    top=Image.new("RGBA",(WIDTH,HEIGHT),(0,0,0,0))
    td=ImageDraw.Draw(top)
    td.rounded_rectangle((29,760,1093,1020),radius=75,fill=(22,46,130,255))
    top.alpha_composite(scene,(sx,sy))
    raw=np.asarray(top).copy()
    yy,xx=np.ogrid[:HEIGHT,:WIDTH]
    # An organic dome and softened sides, clipping only outer scenery.
    dome=38+34*np.abs((xx-WIDTH/2)/(WIDTH/2))**1.8
    sides=7+12*np.sin(yy/63)**2+7*np.sin(yy/30)**2
    mask=((yy>=dome)&(xx>=sides)&(xx<WIDTH-sides)).astype(np.uint8)*255
    raw[:,:,3]=np.minimum(raw[:,:,3],mask)
    out=Image.fromarray(raw,"RGBA")
    lower=np.asarray(filled.crop((0,CUT,WIDTH,1402))).copy()
    ly,lx=np.indices((lower.shape[0],WIDTH),dtype=np.float32)
    # Wave-shaped 20px scene-to-panel feather. Text/QR start far below this.
    phase=3*(1+np.sin(lx/73))+2*(1+np.sin(lx/31))
    t=np.clip((ly-phase)/20,0,1)
    lower[:,:,3]=(lower[:,:,3]*(t*t*(3-2*t))).astype(np.uint8)
    out.alpha_composite(Image.fromarray(lower,"RGBA"),(0,JOIN))
    # Draw the heading LAST: never permit the bridging scenery or partially
    # transparent feather to cut through any lettering.
    hd=ImageDraw.Draw(out)
    hd.rounded_rectangle((338,847,784,923),radius=28,fill=(255,255,255,255))
    title="This item belongs to"
    hfont=ImageFont.truetype(FONT,32)
    hb=hd.textbbox((0,0),title,font=hfont)
    hd.text(((WIDTH-(hb[2]-hb[0]))//2,865),title,font=hfont,fill=(19,53,110,255))
    # Legacy V6.15 dark-blue footer ink is not legible over the Space
    # midnight-blue base. Replace it with higher-contrast white branding.
    # This area stays beneath item and QR bounds; all dynamic fields protected.
    # Cover the pre-existing dark V6.15 footer ink completely first.
    # The item field ends at y=1133 in compact coordinates.
    hd.rounded_rectangle((311,1136,811,1178),radius=8,fill=(43,75,163,255))
    brand="♥ ScanBack Kids"
    bfont=ImageFont.truetype(FONT,27)
    bb=hd.textbbox((0,0),brand,font=bfont)
    hd.text(((WIDTH-(bb[2]-bb[0]))//2,1183),brand,font=bfont,
            fill=(255,255,255,255))
    # Build a white exterior keyline around one closed silhouette.
    ar=np.array(out)
    alpha=(ar[:,:,3]>32).astype(np.uint8)*255
    merged=cv2.morphologyEx(alpha,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(37,37)))
    n,lab,stats,_=cv2.connectedComponentsWithStats(merged,8)
    largest=1+int(np.argmax(stats[1:,cv2.CC_STAT_AREA]))
    coherent=np.uint8(lab==largest)*255
    # Ensure source art and panel form one physical outline.
    if int(cv2.connectedComponents(coherent,8)[0])-1!=1:raise RuntimeError("NON_CONNECTED_CUTLINE")
    border=cv2.dilate(coherent,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
    base=np.zeros((HEIGHT,WIDTH,4),dtype=np.uint8)
    base[border>0]=[255,255,255,255]
    keyline=Image.fromarray(base,"RGBA")
    ar[:,:,3]=np.minimum(ar[:,:,3],coherent)
    keyline.alpha_composite(Image.fromarray(ar,"RGBA"))
    if cv2.connectedComponents(np.uint8(np.array(keyline.getchannel("A"))>50),8)[0]-1!=1:
        raise RuntimeError("KEYLINE_DISCONNECTED")
    return keyline

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",type=int,default=1)
    ap.add_argument("--end",type=int,default=10)
    ap.add_argument("--allow-deprecated-generic-research",action="store_true",
                    help="Run historical non-approved generic composition only for isolated research")
    args=ap.parse_args()
    if not args.allow_deprecated_generic_research:
        raise SystemExit("BLOCKED: Deprecated Space generic renderer does not match approved Nov 12 integrated stickers. Use render_approved_space_01_10.py with exact PNG reference SHA files.")
    assert (args.start,args.end) in ((1,10),(11,20))
    registry={r["id"]:r for r in json.loads(REGISTER.read_text())["designs"]}
    cfg=json.loads(CFG.read_text())
    eng=text_engine.get_engine()
    case_list=[("MIRA","School Bag"),("KRISHNAANSH","School Water Bottle"),("ZOE",""),("AARAV","Toy Box")]
    total=[]
    previews=[]
    for number in range(args.start,args.end+1):
        tag=f"SPACE-{number:02d}"
        rec=registry[tag]
        path=ROOT/rec["artwork_path"]
        assert path==ROOT/f"assets/print-masters/space/{number:02d}.webp"
        sha=hashlib.sha256(path.read_bytes()).hexdigest()
        if sha!=rec["artwork_sha256"]:raise RuntimeError(tag+"_SHA_FAILED")
        with Image.open(path) as image: art=image.convert("RGBA")
        if list(art.size)!=rec["artwork_dimensions_px"]:raise RuntimeError(tag+"_DIMENSION_FAILED")
        base=static_template(cfg)
        work=OUT/tag
        work.mkdir(parents=True,exist_ok=True)
        tests=[]
        for name,item in case_list:
            url="https://example.com/scanback-qa/"+tag
            fill,meta=text_engine.sticker(base,cfg,eng,name,item,url)
            proof=render_scene(art,fill,meta)
            suffix=name+("_BLANK" if not item else "")
            proof_path=work/(tag.replace("-","_")+"_"+suffix+"_QA.png")
            proof.save(proof_path)
            box=meta["qr"]["bounds"]
            # QR bbox is translated -120px by the compact crop.
            qr=(box[0],box[1]-120,box[2],box[3]-120)
            read,_,_=cv2.QRCodeDetector().detectAndDecode(np.array(proof.convert("RGB").crop(qr)))
            if read!=url:raise RuntimeError(tag+"_QR_PNG_FAILED_"+name)
            if not meta["name"]["passed"] or not meta["item"]["passed"]:
                raise RuntimeError(tag+"_TEXT_FAILED_"+name)
            tests.append({"name":name,"item":item,"name_fit":True,"item_fit":True,"png_qr_pass":True})
            if name=="MIRA":
                a4=work/(tag.replace("-","_")+"_97MM_A4_QA.pdf")
                pdf_proof(proof,a4)
                pdf_ok=verify_a4_qr(a4,box,url)
                outline=qa_outline(proof,work)
                if outline["connected_components"]!=1:raise RuntimeError(tag+"_CUTLINE_MULTIPLE")
                previews.append((tag,proof.copy()))
        report={"id":tag,"registered_3d_source":str(path.relative_to(ROOT)),
                "registered_source_sha256":sha,"source_size":list(art.size),
                "source_checksum_and_dimensions_verified":True,
                "historical_original_visual_identity_verified":False,
                "historical_design_specific_composite_verified":False,
                "reference_geometry":"V6.15 authenticated dynamic name/item/QR from DINO-11, Space-themed panel proposal",
                "source_art_contained_without_cover_crop":True,
                "name_item_scenarios":tests,"a4_sample_qr_pass":pdf_ok,
                "diecut_review":outline,"visual_review":"PENDING",
                "sample_qr_only":True,"commercial_print_approved":False,
                "checkout_enabled":False,"real_qr_enabled":False,"dispatch_allowed":False}
        (work/(tag.replace("-","_")+"_QA_REPORT.json")).write_text(json.dumps(report,indent=2)+"\n")
        total.append({"id":tag,"source_sha":sha,"cases":len(tests),"a4_qr":pdf_ok,
                      "components":outline["connected_components"],"status":"DIGITAL_QA_PASS_VISUAL_REVIEW_PENDING"})
        print(json.dumps(total[-1]),flush=True)
    board=Image.new("RGB",(5*330,2*445),"#eef1f7")
    draw=ImageDraw.Draw(board)
    for i,(tag,image) in enumerate(previews):
        image.thumbnail((305,405))
        x=(i%5)*330+(330-image.width)//2
        y=(i//5)*445+8
        board.paste(image,(x,y),image)
        draw.text(((i%5)*330+15,(i//5)*445+414),tag,font=ImageFont.truetype(FONT,18),fill="#18315b")
    board.save(OUT/f"SPACE_{args.start:02d}_{args.end:02d}_CONTACT_SHEET.jpg",quality=90)
    (OUT/f"SPACE_{args.start:02d}_{args.end:02d}_BATCH_QA.json").write_text(json.dumps(total,indent=2)+"\n")
    print(json.dumps({"batch":f"{args.start}-{args.end}","passed":len(total),"commercial":False}))
if __name__=="__main__":main()
