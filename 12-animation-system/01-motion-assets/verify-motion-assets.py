#!/usr/bin/env python3
"""Read-only STEP 3 verifier. Run in a compatible environment with Pillow installed.
Usage: python verify-motion-assets.py /path/to/vini-ai-studio-education-v3.zip
Or supply an extracted master/repository directory. Does not require GitHub credentials.
"""
import argparse, collections, hashlib, io, json, pathlib, sys, zipfile
from PIL import Image
VISUAL = '10-asset-index/master-asset-index.json'
AUDIO = '05-audio/audio-asset-index.json'
PILOT = '05-audio/06-audio-production/templates/TEST-006-unified-production-plan.json'
def sha(b): return hashlib.sha256(b).hexdigest()
def require(condition, message):
    if not condition: raise ValueError(message)
def load_source(path):
    p = pathlib.Path(path)
    if p.is_dir():
        def read(rel):
            f = (p / rel).resolve()
            require(f.is_relative_to(p.resolve()), 'Path escapes source root')
            return f.read_bytes()
        return read, None
    z = zipfile.ZipFile(p)
    require(z.testzip() is None, 'Archive CRC failure')
    names = [n for n in z.namelist() if n.endswith('/'+VISUAL) or n==VISUAL]
    require(len(names)==1, 'Expected exactly one master index')
    prefix = names[0][:-len(VISUAL)]
    return lambda rel:z.read(prefix+rel),z

def classify(a):
    if a['category']=='background': return 'background'
    if a['category']=='character':
        if a['variant']=='pose' or a['id']=='CHAR-001-TRANSPARENT-2D': return 'character_full_body'
        if a['variant']=='expression': return 'expression_standalone'
        return 'reference_only'
    if a['variant']=='bilingual': return 'bilingual_composite'
    if a['variant']=='symbol': return 'educational_symbol'
    return 'object_illustration'

def measure(a, b):
    require(sha(b)==a['sha256'], a['id']+' source SHA mismatch')
    require(len(b)==a['bytes'], a['id']+' byte count mismatch')
    with Image.open(io.BytesIO(b)) as im:
        im.load(); w,h=im.size
        require(im.format=='PNG' and [w,h]==[a['width'],a['height']] and im.mode==a['color_mode'],a['id']+' PNG metadata mismatch')
        alpha=im.convert('RGBA').getchannel('A'); hist=alpha.histogram()
        box=alpha.getbbox(); core=alpha.point(lambda x:255 if x>=128 else 0).getbbox()
    require(box is not None and core is not None,a['id']+' empty/low-alpha image')
    require((hist[0]>0)==a['transparent'],a['id']+' transparency mismatch')
    l,t,r,bt=box; cw,ch=r-l,bt-t
    require(0<=l<r<=w and 0<=t<bt<=h,a['id']+' invalid bounds')
    return {'asset_id':a['id'],'source_size_px':[w,h],'source_color_mode':a['color_mode'],'has_zero_alpha_pixels':hist[0]>0,'has_partial_alpha_pixels':sum(hist[1:255])>0,'alpha_nonzero_bbox_ltrb':list(box),'alpha_ge128_bbox_ltrb':list(core),'visible_size_px':[cw,ch],'transparent_outer_margins_ltrb':[l,t,w-r,h-bt],'virtual_crop_available':list(box)!=[0,0,w,h],'visible_bbox_area_fraction':round(cw*ch/(w*h),6),'nonzero_alpha_pixel_fraction':round((w*h-hist[0])/(w*h),6)}

def mapping(a,m):
    k=classify(a); uv=None if k=='reference_only' else ([0.5,1.0] if k=='character_full_body' else [0.5,0.5])
    l,t,r,b=m['alpha_nonzero_bbox_ltrb']; cw,ch=m['visible_size_px']
    xy=None if uv is None else [l+uv[0]*cw,t+uv[1]*ch]
    notes={'character_full_body':'Geometric lower center only; inspect feet or seated contact and pose alignment.', 'expression_standalone':'Independent expression sprite; no face overlay or mouth rig.', 'background':'Full rectangular background; reviewed camera framing only.', 'reference_only':'Reference sheet or palette, not a runtime sprite.', 'bilingual_composite':'Image and embedded labels move together; preserve legibility.', 'educational_symbol':'Whole symbol; preserve orientation and legibility.', 'object_illustration':'Whole illustration; no articulated parts.'}
    return {'asset_id':a['id'],'motion_class':k,'coordinate_space':'visible_alpha_bounds','anchor_uv':uv,'pivot_uv':uv,'anchor_source_xy_px':xy,'pivot_source_xy_px':xy,'placement_anchor_semantics':'target position in fitted slot' if uv is not None else None,'pivot_semantics':'transform origin within fitted sprite' if uv is not None else None,'geometry_status':'COMPUTED' if uv is not None else 'NOT_APPLICABLE','alignment_review':'NOT_RUN' if uv is not None else 'NOT_APPLICABLE','note':notes[k]}

def eligibility(a):
    k=classify(a); foreground=k not in ['reference_only','background']
    if foreground:
        allowed=['translate','uniform_scale','opacity']; review=['rotation','bounce','float','pop','pose_swap'] if k=='character_full_body' else ['rotation','bounce','float','pop']
        if k=='expression_standalone': review+=['expression_swap_standalone']
        if k in ['bilingual_composite','educational_symbol']: review=['gentle_emphasis'];
    elif k=='background': allowed=['camera_pan','camera_zoom','scene_fade']; review=['cover_crop']
    else: allowed=[]; review=[]
    return {'asset_id':a['id'],'motion_class':k,'eligibility':'FOREGROUND_CANDIDATE' if foreground else ('BACKGROUND_ONLY' if k=='background' else 'REFERENCE_ONLY'),'candidate_operations':allowed,'requires_visual_review':review,'not_supported':['independent_limb_motion','skeletal_rig','lip_sync','face_overlay'] if k.startswith('character') or k=='expression_standalone' else [],'runtime_status':'NOT_RUN','approval_status':'Pending' if k!='reference_only' else 'Not applicable'}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('source'); args=ap.parse_args(); here=pathlib.Path(__file__).resolve().parent
    read,z=load_source(args.source)
    try:
        reg,bb,mp,el=[json.loads((here/f).read_text(encoding='utf-8')) for f in ['motion-asset-register.json','alpha-bounds-index.json','anchor-pivot-mapping.json','motion-eligibility.json']]
        for p,h in reg['source_sha256'].items(): require(sha(read(p))==h,'Source metadata changed: '+p)
        src=json.loads(read(VISUAL)); audio=json.loads(read(AUDIO)); pilot=json.loads(read(PILOT)); assets=src['assets']; ids={a['id'] for a in assets}
        require(len(assets)==len(ids)==282,'Visual count/unique IDs')
        require(len(audio['records'])==len({a['audio_id'] for a in audio['records']})==404,'Audio count/unique IDs')
        require(all(a['status']=='Planned' and a['license_status']=='Pending' and not a['files'] for a in audio['records']),'Audio status changed')
        require(audio['release_gate']=='BLOCKED','Audio release gate')
        for d in [reg,bb,mp,el]:
            require(len(d['records'])==282 and {r['asset_id'] for r in d['records']}==ids,'Metadata ID coverage')
        rows=[{r['asset_id']:r for r in d['records']} for d in [reg,bb,mp,el]]
        for a in assets:
            i=a['id']; m=measure(a,read(a['repository_path'])); k=classify(a)
            require(rows[1][i]==m,'Bounds mismatch: '+i)
            require(rows[2][i]==mapping(a,m),'Anchor mapping mismatch: '+i)
            require(rows[3][i]==eligibility(a),'Eligibility mismatch: '+i)
            require(rows[0][i]==register_record(a,m),'Register mismatch: '+i)
        require(pilot['timeline_seconds']==45 and len(pilot['scenes'])==6,'Pilot timing')
        require(all(s['related_visual_assets'] and set(s['related_visual_assets'])<=ids for s in pilot['scenes']),'Pilot source references')
        require(pilot['scenes'][4]['response_pause']=={'start_seconds':35,'end_seconds':40},'Protected pause changed')
        require(reg['counts']['motion_class']==dict(collections.Counter(classify(a) for a in assets)),'Class counts')
        require(reg['release_gate']=='BLOCKED' and not reg['derived_files'],'Release gate or derivative records changed')
        print(json.dumps({'status':'PASS','visual_checked':282,'audio_planned':404,'class_counts':reg['counts']['motion_class'],'bounds_checked':282,'pivot_rows_checked':282,'eligibility_rows_checked':282,'pilot_references':'PASS','derivative_files':0,'runtime':'NOT_RUN','release_gate':'BLOCKED'},indent=2))
    finally:
        if z: z.close()

def register_record(a,m):
    k=classify(a)
    return {'asset_id':a['id'],'concept_id':a['concept_id'],'name_id':a['name_id'],'name_en':a['name_en'],'category':a['category'],'collection_id':a['collection_id'],'variant':a['variant'],'has_label':a['has_label'],'repository_path':a['repository_path'],'source_version':a['version'],'sha256':a['sha256'],'bytes':a['bytes'],'source_size_px':m['source_size_px'],'visible_size_px':m['visible_size_px'],'motion_class':k,'bounds_ref':a['id'],'anchor_pivot_ref':a['id'],'eligibility_ref':a['id'],'source_integrity':'PASS','motion_approval':'Pending' if k!='reference_only' else 'Not applicable','derivative_ids':[]}

if __name__=='__main__':
    try: main()
    except Exception as exc:
        print(json.dumps({'status':'FAIL','error':str(exc),'release_gate':'BLOCKED'})); sys.exit(1)
