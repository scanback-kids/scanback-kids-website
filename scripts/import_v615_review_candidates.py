#!/usr/bin/env python3
"""Stage exact V6.15 *review* PNG binaries from a locally downloaded recovery ZIP.

Does not touch production assets, activate checkout, or assert printer approval.
Run only on the protected integration branch.
"""
import argparse, hashlib, io, json, pathlib, shutil, subprocess, sys, zipfile
from PIL import Image

BRANCH="integration/production-v615-gated-20261220"
ALLOWED_THEMES={"space","rainbow","dino","sports"}

def git(*argv):
    return subprocess.check_output(["git",*argv],text=True).strip()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive",help="ScanBack_V615_Recovered_45_Integrated_Review_20261220.zip")
    p.add_argument("--verify-only",action="store_true",help="Validate every SHA without copying")
    args=p.parse_args()
    repo=pathlib.Path(git("rev-parse","--show-toplevel"))
    branch=git("branch","--show-current")
    if branch!=BRANCH:
        raise SystemExit(f"Safety stop: checkout {BRANCH}, current branch is {branch!r}")
    with zipfile.ZipFile(args.archive) as z:
        if z.testzip() is not None: raise ValueError("Archive CRC failed")
        manifest=json.loads(z.read("MANIFEST.json"))
        assert manifest["release_gates"]=={"commercial_printing":False,"paid_checkout":False,"dispatch":False,"customer_real_qr":False}
        entries=manifest["files"]
        assert len(entries)==45
        seen=set()
        for e in entries:
            design=e["design_id"]
            theme,number=design.split("-")
            assert theme.lower() in ALLOWED_THEMES and int(number) in range(1,25)
            assert design not in seen
            seen.add(design)
            src=e["archive_path"]
            assert src==f"approved-review-candidates/{theme.lower()}/{number}.png"
            content=z.read(src)
            if hashlib.sha256(content).hexdigest()!=e["sha256"]:raise ValueError("SHA mismatch "+design)
            if len(content)!=e["byte_size"]:raise ValueError("Size mismatch "+design)
            with Image.open(io.BytesIO(content)) as im:
                im.verify()
            target=repo/"assets"/"v615-review-candidates"/theme.lower()/f"{number}.png"
            if not args.verify_only:
                target.parent.mkdir(parents=True,exist_ok=True)
                if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest()!=e["sha256"]:
                    raise ValueError("Refusing to overwrite mismatched image "+str(target))
                target.write_bytes(content)
        if not args.verify_only:
            m=repo/"prepress"/"v615-recovered-45-import-manifest.json"
            m.parent.mkdir(parents=True,exist_ok=True)
            m.write_text(json.dumps(manifest,indent=2)+"\n")
        print(f"VERIFIED {len(entries)} exact PNG candidates; copied={not args.verify_only}")
        print("IMPORTANT: Production originals and print dispatch remain blocked. Fix SPACE-16, SPACE-23, and missing 51 integrated files.")
if __name__=="__main__":
    main()
