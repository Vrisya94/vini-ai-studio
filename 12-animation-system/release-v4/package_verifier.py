#!/usr/bin/env python3
"""Verify an extracted v4 edition. Offline, read-only; no execution of bundled code."""
import argparse,hashlib,json,struct,sys
from pathlib import Path
R='12-animation-system/release-v4/'
V='10-asset-index/master-asset-index.json'
A='05-audio/audio-asset-index.json'
M='12-animation-system/07-motion-timeline/master-motion-index.json'
T='12-animation-system/08-animation-templates/animation-template-register.json'
def require(ok,msg):
    if not ok:raise ValueError(msg)
def safe(root,rel):
    p=Path(rel);require(bool(rel) and not p.is_absolute() and '..' not in p.parts and '\\' not in rel and p.as_posix()==rel,'unsafe path '+rel)
    q=root/p;require(q.resolve().is_relative_to(root) and all(not x.is_symlink() for x in [q,*q.parents] if x!=root and x.is_relative_to(root)) and q.is_file(),'missing/unsafe file '+rel);return q
def sha(b):return hashlib.sha256(b).hexdigest()
def read(root,p):return json.loads(safe(root,p).read_text(encoding='utf8'))
def check(root,p,record):
    q=safe(root,p);require(q.stat().st_size==record['bytes'],'size mismatch '+p);b=q.read_bytes();require(sha(b)==record['sha256'],'hash mismatch '+p);return b
def check_png(root,x):
    p=x['repository_path'];b=check(root,p,x);require(b[:8]==b'\x89PNG\r\n\x1a\n' and b[12:16]==b'IHDR' and struct.unpack('>II',b[16:24])==(x['width'],x['height']),'PNG header mismatch '+p)
def verify(root):
    root=Path(root).resolve();m=read(root,'package-manifest.json');require(m['version']=='4.0' and m['edition'] in ('full-master','cloud-lite','hydrated-runtime') and m['release_gate']=='BLOCKED','manifest identity/release')
    lite=m['edition']=='cloud-lite';records=m['files'];require(isinstance(records,dict) and 'package-manifest.json' not in records,'manifest entries');require(m['total_files']==len(records)+1,'file count')
    actual=set()
    for q in root.rglob('*'):
        require(not q.is_symlink(),'symlink '+str(q))
        if q.is_file():actual.add(q.relative_to(root).as_posix())
    require(actual==set(records)|{'package-manifest.json'},'file membership mismatch missing='+str(sorted((set(records)|{'package-manifest.json'})-actual)[:5])+' extra='+str(sorted(actual-set(records)-{'package-manifest.json'})[:5]))
    for p,rec in records.items():
        b=check(root,p,rec)
        if p.endswith('.json'):json.loads(b)
    v=read(root,V)['assets'];a=read(root,A)['records'];mo=read(root,M)['records'];t=read(root,T)['records'];require(len(v)==len({x['id'] for x in v})==282 and len({x['repository_path'] for x in v})==282,'visual inventory');require(len(a)==len({x['audio_id'] for x in a})==404 and all(x['status']=='Planned' and not x['files'] and x['release_gate']=='BLOCKED' for x in a),'audio inventory/release');require(len(mo)==len({x['motion_id'] for x in mo})==36 and len(t)==len({x['template_id'] for x in t})==8,'motion/template inventory')
    require(m['visual_catalog_count']==282 and m['included_png_count']==(0 if lite else 282),'visual manifest count')
    png_paths={x['repository_path'] for x in v};require({p for p in actual if p.lower().endswith('.png')}==(set() if lite else png_paths),'PNG scope')
    require(not any(Path(p).suffix.lower() in ('.wav','.mp3','.mp4','.webm','.m4a','.flac','.ogg','.mov','.ttf','.otf') for p in actual),'unexpected audio/video/font')
    for x in v:
        if not lite:check_png(root,x)
    require(m['omitted_png_count']==(282 if lite else 0),'omitted count')
    for x in mo:require(sha(safe(root,'12-animation-system/'+x['preset_path']).read_bytes())==x['sha256'],'motion preset hash')
    for x in t:require(sha(safe(root,'12-animation-system/08-animation-templates/'+x['profile_path']).read_bytes())==x['sha256'],'template profile hash')
    inv=read(root,R+'source-inventory-v4.json');require(len(inv['files'])==len({x['source_path'] for x in inv['files']})==664,'source inventory')
    preserved=0
    for x in inv['files']:
        if lite and x['source_path'] in png_paths:continue
        check(root,x['preserved_path'],x);preserved+=1
    require(sum(x['source_path'].startswith('12-animation-system/') for x in inv['files'])==222,'previous animation count')
    require(not read(root,'05-audio/audio-rights-register.json')['records'],'rights register changed')
    cfg=read(root,'12-animation-system/09-animation-engine/runtime-config.json');require(all(cfg[k] is False for k in ('audio_enabled','subtitle_enabled','cloud_enabled','network_required')),'runtime not disabled')
    require(read(root,R+'release-readiness-report.json')['release_gate']=='BLOCKED','release gate')
    # Root skill identity is edition-specific. Hydrated runtime retains Lite instructions.
    expected='skill-full.md' if m['edition']=='full-master' else 'skill-lite.md'
    require(safe(root,'SKILL.md').read_bytes()==safe(root,R+expected).read_bytes(),'skill mismatch')
    require(safe(root,'ASSET-REGISTRY.md').read_bytes()==safe(root,R+'asset-registry-v4.md').read_bytes(),'registry mismatch')
    return {'status':'PASS','edition':m['edition'],'total_files':len(actual),'manifest_sha256':sha(safe(root,'package-manifest.json').read_bytes()),'source_files_preserved_verified':preserved,'original_png_verified':0 if lite else 282,'external_png_required':282 if lite else 0,'audio_ids':404,'motion_ids':36,'templates':8,'previous_animation_files':222,'render_ready_asset_bytes':not lite,'release_gate':'BLOCKED'}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('root',type=Path);args=ap.parse_args()
    try:print(json.dumps(verify(args.root),indent=2))
    except Exception as e:print(json.dumps({'status':'FAIL','error':str(e),'release_gate':'BLOCKED'}));sys.exit(1)
