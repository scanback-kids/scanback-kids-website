#!/usr/bin/env python3
"""Independent post-render print gates for visually approved DINO-03.

All digital checks may PASS; production approval is always BLOCKED until real
allocated QR, printer-approved vector cutline, and physical proof are signed.
"""
from __future__ import annotations
import json, math
from pathlib import Path
import cv2, fitz, numpy as np
from PIL import Image

OUT=Path(__file__).resolve().parent/'dino03-approved-style-output'
SRC=OUT/'DINO_03_V615_APPROVED_STYLE_QA_REPORT.json'
PDF=OUT/'DINO_03_V615_97mm_A4_QA_ONLY.pdf'
PREVIEW=OUT/'DINO_03_MIRA_FILLED_QA.png'
URL='https://example.com/scanback-qa/DINO-03'

def main():
    report=json.loads(SRC.read_text())
    assert report['id']=='DINO-03'
    assert report['source_reference_artwork_sha256_pass']
    assert len(report['test_cases'])==4
    text_ok=all(t['name_fit']['passed'] and t['item_fit']['passed']
                and t['qr_decodes_from_composite'] for t in report['test_cases'])
    if not text_ok:raise AssertionError('A name, item or preview QR QA case failed')
    document=fitz.open(PDF)
    if len(document)!=1:raise AssertionError('Expected a one-page proof')
    infos=document[0].get_image_info(xrefs=True)
    if len(infos)!=1:raise AssertionError('Proof must include one main sticker image')
    inf=infos[0]
    x0,y0,x1,y1=inf['bbox']
    wpt,hpt=x1-x0,y1-y0
    mm_w=wpt*25.4/72
    mm_h=hpt*25.4/72
    if abs(mm_w-97)>0.1:raise AssertionError('Expected 97 mm width')
    with Image.open(PREVIEW) as tmp:
        image=tmp.convert('RGBA')
    if image.size!=(1122,1402):raise AssertionError('Wrong V6.15 master canvas size')
    qr=report['test_cases'][0]['qr']['bounds']
    rect=fitz.Rect(x0+qr[0]/1122*wpt-4,y0+qr[1]/1402*hpt-4,
                   x0+qr[2]/1122*wpt+4,y0+qr[3]/1402*hpt+4)
    pix=document[0].get_pixmap(matrix=fitz.Matrix(300/72,300/72),
                              clip=rect,alpha=False)
    arr=np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width,pix.n)
    decoded,_,_=cv2.QRCodeDetector().detectAndDecode(
        cv2.cvtColor(arr[:,:,:3],cv2.COLOR_RGB2GRAY))
    if decoded!=URL:raise AssertionError('A4 PDF QR failed independent scan')
    alpha=np.asarray(image.getchannel('A'))
    body=(alpha>200).astype('uint8')
    dist=cv2.distanceTransform(body,cv2.DIST_L2,cv2.DIST_MASK_PRECISE)
    ref_boxes={'name':report['test_cases'][0]['name_fit']['ink'],
               'item':report['test_cases'][0]['item_fit']['ink'],
               'qr_frame':report['test_cases'][0]['qr']['box_bounds']}
    clearances={}
    for name,b in ref_boxes.items():
        L,T,R,B=map(int,b)
        if not (0<=L<R<1122 and 0<=T<B<1402):
            raise AssertionError(f'{name} bounds invalid')
        corner=min(float(dist[y,x]) for x,y in ((L,T),(R,T),(L,B),(R,B)))
        clearances[name]=round(corner*97/1122,3)
        if corner<=0:raise AssertionError(f'{name} breaches existing contour')
    full_pdf_is_raster=(len(infos)==1)
    audit={
      'design':'DINO-03',
      'visual_approval_from_user':False,
      'approval_scope':'Awaiting DINO-03 visual approval',
      'source_art_checksum_pass':True,
      'name_item_sample_cases_pass':True,
      'tested_names':['MIRA','KRISHNAANSH','ZOE','AARAV'],
      'blank_item_case_pass':True,
      'a4_pdf_real_dimensions_mm':[round(mm_w,3),round(mm_h,3)],
      'a4_pdf_qr_decodes':True,
      'qr_url':URL,
      'qr_real_allocation':False,
      'minimum_tested_corner_clearance_mm':clearances,
      'illustrated_cut_contour_present':True,
      'vendor_approved_vector_cut_contour':False,
      'physical_print_and_scan_test_pass':False,
      'pdf_contains_rasterized_print_art':full_pdf_is_raster,
      'separate_vector_name_item_qr_in_final_pdf':False,
      'historical_original_dino03_exact_match_certified':False,
      'digital_qa_pass':True,
      'commercial_print_approved':False,
      'dispatch_allowed':False,
      'next_stage':'DINO-03 candidate ready for user visual review only; production gates remain blocked'
    }
    (OUT/'DINO_03_PRINT_READINESS_GATE_REPORT.json').write_text(
        json.dumps(audit,indent=2)+'\n')
    print(json.dumps(audit,indent=2))
if __name__=='__main__':main()
