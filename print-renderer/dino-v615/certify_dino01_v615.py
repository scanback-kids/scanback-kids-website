#!/usr/bin/env python3
"""Fail-closed DINO-01 exact V6.15 composite certification evidence.

Uses the SAME 96-catalog/20-original data and comparisons as the V6.15
expansion audit. Source-locked illustration is NOT a historical print master.
Never promotes production. The report records evidence independently of
whether an exact original composite is available.
"""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path
from PIL import Image, ImageChops

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'print-renderer/dino-v615/dino01-v615-certification'
CAT=ROOT/'docs/development-artwork-audit/v615-candidate-manifest.json'
REG=ROOT/'print-renderer/v615_96_geometry_registry.json'
LEG=[ROOT/'print-renderer/v615_legacy_geometry_mixed_and_dino07_10.json',
     ROOT/'print-renderer/v615_legacy_geometry_dino11_20.json']

def rgb(path):
    with Image.open(path) as original:
        im=original.convert('RGBA')
        bg=Image.new('RGBA',im.size,'white')
        return Image.alpha_composite(bg,im).convert('RGB')

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    cat=json.loads(CAT.read_text(encoding='utf-8'))
    reg=json.loads(REG.read_text(encoding='utf-8'))
    rows=cat['items']
    row=next(r for r in rows if r['id']=='DINO-01')
    rr=next(r for r in reg['designs'] if r['id']=='DINO-01')
    all_legacy=sum((json.loads(p.read_text())['rows'] for p in LEG),[])
    assert len(rows)==96 and len(all_legacy)==20
    src=ROOT/row['candidate_path']
    src_sha=hashlib.sha256(src.read_bytes()).hexdigest()
    src_valid=(src_sha==row['candidate_sha256']==rr['artwork_sha256'])
    src_image=rgb(src)
    matches=[]
    same_size=[]
    for old in all_legacy:
        path=ROOT/old['master_path']
        original=rgb(path)
        if original.size==src_image.size:
            same_size.append(old['id'])
            if ImageChops.difference(src_image,original).getbbox() is None:
                matches.append(old['id'])
    # Full original sticker composite, not merely picture source, must exist
    # and be checked. The registry deliberately does not infer geometry.
    reference_path=rr['approved_composite_path']
    geometry_complete=all(rr.get(k) is not None for k in
                          ('name_box','item_box','qr_box','diecut_contour','geometry_evidence'))
    original_present=bool(reference_path and (ROOT/reference_path).is_file())
    reference_sha_verified=False
    if original_present:
        reference_sha_verified=hashlib.sha256((ROOT/reference_path).read_bytes()).hexdigest()==rr['approved_composite_sha256']
    ready=bool(src_valid and original_present and reference_sha_verified
               and geometry_complete and rr.get('composite_approved') is True
               and rr.get('geometry_status')=='ARTWORK_SPECIFIC_COMPOSITE_VERIFIED')
    # A newly rendered QA candidate (current DINO-01 workflow) can be source
    # valid without being pixel identical to the historical composite.
    report={
      'design':'DINO-01',
      'approved_identity':'green T-Rex',
      'v615_expansion_catalog_records':len(rows),
      'v615_recovered_legacy_masters_checked':len(all_legacy),
      'source_sha256':src_sha,
      'approved_source_checksum_pass':src_valid,
      'illustration_dimensions_px':list(src_image.size),
      'legacy_masters_same_canvas_size':same_size,
      'legacy_masters_pixel_identical_to_approved_illustration':matches,
      'registry_original_approved_composite_path':reference_path,
      'historical_integrated_composite_available':original_present,
      'historical_composite_sha256_verified':reference_sha_verified,
      'registered_design_specific_name_item_qr_diecut_geometry':geometry_complete,
      'registry_composite_approved':rr.get('composite_approved') is True,
      'registry_geometry_status':rr.get('geometry_status'),
      'v615_historical_exact_composition_certified':ready,
      'current_candidate_is_a_reconstruction_not_original':True,
      'commercial_print_approved':False,
      'next_gate':'Recover a proven original DINO-01 full V6.15 sticker composition with original illustrated plates and contour OR approve a newly reconstructed layout as a new master; these are not equivalent to historical exact-match certification.'
    }
    (OUT/'DINO_01_V615_EXACT_MATCH_CERTIFICATION.json').write_text(
        json.dumps(report,indent=2)+'\n',encoding='utf-8')
    lines=[
      '# DINO-01 V6.15 original composition certification',
      '',
      '**Final verdict: '+('PASS' if ready else 'BLOCKED — cannot certify historical exact match')+'**',
      '',
      '| Test | Result |','|---|---|',
      f'| Approved green T-Rex illustration SHA256 | {"PASS" if src_valid else "FAIL"} |',
      f'| Recovered legacy masters checked | {len(all_legacy)} |',
      f'| Identical legacy composite candidate | {", ".join(matches) if matches else "None"} |',
      f'| Original approved integrated composite present | {"YES" if original_present else "NO"} |',
      f'| Registered name/item/QR/die-cut geometry | {"YES" if geometry_complete else "NO"} |',
      f'| Original V6.15 exact-match certification | {"PASS" if ready else "BLOCKED"} |',
      '',
      'The current new layout may still be reviewed as a **new** V6.15-style master.',
      'This test does not claim the standalone illustration should be pixel-identical to a full sticker;',
      'it checks evidence availability without inventing approval or transferring unrelated geometry.',
      '',
      '**QA only. Do not change main, print approval, checkout or dispatch.**'
    ]
    (OUT/'DINO_01_V615_EXACT_MATCH_CERTIFICATION.md').write_text('\n'.join(lines)+'\n')
    print(json.dumps(report,indent=2))
    return 0 if src_valid else 1

if __name__=='__main__':
    sys.exit(main())
