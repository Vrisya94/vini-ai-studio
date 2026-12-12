#!/usr/bin/env python3
"""Create new asset-complete staging directory from verified Lite + authorized PNG tree.
No network, no credentials, no edits to input trees. Run only in an authorized compatible environment."""
import argparse, json, shutil, tempfile, sys
from pathlib import Path
sys.dont_write_bytecode=True
from package_verifier import verify,read,check_png,safe,sha,require,V

def assemble(lite,asset_root,destination):
    lite=Path(lite).resolve();asset_root=Path(asset_root).resolve();destination=Path(destination).resolve()
    require(verify(lite)['edition']=='cloud-lite','input must be verified Cloud Lite')
    require(not destination.exists() and destination.parent.is_dir(),'destination must be new, parent must exist')
    require(not any(destination.is_relative_to(p) or p.is_relative_to(destination) for p in (lite,asset_root)),'destination overlaps input')
    rows=read(lite,V)['assets']
    # Preflight every original before staging; only read exact catalog paths.
    for x in rows:check_png(asset_root,x)
    temp=Path(tempfile.mkdtemp(prefix='.vini-stage-',dir=destination.parent))
    try:
        shutil.copytree(lite,temp,dirs_exist_ok=True)
        m=read(temp,'package-manifest.json')
        for x in rows:
            p=x['repository_path'];q=temp/p;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(safe(asset_root,p),q);check_png(temp,x);m['files'][p]={'bytes':x['bytes'],'sha256':x['sha256']}
        m.update(edition='hydrated-runtime',included_png_count=282,omitted_png_count=0,total_files=len(m['files'])+1)
        (temp/'package-manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
        report=verify(temp);require(not destination.exists(),'destination exists');temp.rename(destination);return report
    finally:
        if temp.exists():shutil.rmtree(temp)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('lite');ap.add_argument('asset_root');ap.add_argument('destination');args=ap.parse_args()
    try:print(json.dumps(assemble(args.lite,args.asset_root,args.destination),indent=2))
    except Exception as e:print(json.dumps({'status':'FAIL','error':str(e),'release_gate':'BLOCKED'}));sys.exit(1)
