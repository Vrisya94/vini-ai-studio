#!/usr/bin/env python3
"""Read-only tests for STEP 7. No installation on MacBook required."""
import argparse, copy, hashlib, json, math, sys, importlib.util
from pathlib import Path
sys.dont_write_bytecode=True
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,required=True);ap.add_argument('--storyboard',type=Path);args=ap.parse_args();root=args.root;B=root/'12-animation-system';C=B/'05-camera-motion'
spec=importlib.util.spec_from_file_location('cam',C/'sample-camera-motion.py');cam=importlib.util.module_from_spec(spec);spec.loader.exec_module(cam)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();read=cam.load;checks=[]
def ok(label,condition):
    if not condition:raise AssertionError(label)
    checks.append(label)
vis=read(root/'10-asset-index/master-asset-index.json')['assets'];v={r['id']:r for r in vis};ok('282 original PNG checksums',len(vis)==len(v)==282 and all(sha(root/r['repository_path'])==r['sha256'] for r in vis))
audio=read(root/'05-audio/audio-asset-index.json')['records'];ok('404 unique planned Audio IDs',len(audio)==len({r['audio_id'] for r in audio})==404 and all(r['status']=='Planned' and not r['files'] for r in audio))
reg=read(C/'camera-motion-register.json');p=read(C/'TEST-006-camera-motion-plan.json');ok('source hashes',reg['source_sha256']==p['source_sha256'] and all(sha(root/s)==h for s,h in reg['source_sha256'].items()))
ps=cam.library();ok('eight unique presets',len(ps)==8 and set(ps)=={'MOT-CAM-'+s for s in ['STATIC-001','ZOOM-001','ZOOM-002','PAN-001','PAN-002','PAN-003','PAN-004','FOCUS-001']})
# Reference geometry: interior bounds leave space for all pans.
ref=[[.22,.26,.38,.72],[.60,.32,.78,.68]];target=ref[1];resolved=cam.focus(target,ref);ok('focus feasible and constrained',resolved['center_constrained'] and cam.safe(cam.project(cam.union(ref),resolved['camera'],20)))
count=0;geometry=0;screen_tests=0;synthetic=[[.1,.06,.9,.18],[.20,.91,.80,.95],[.86,.06,.94,.11]]
for mid,pr in ps.items():
    r=resolved['camera'] if pr['scope']=='resolved_focus' else None
    for f in range(pr['duration_frames']+1):
        c=cam.sample(pr,f,r);bg=cam.project([0,0,1,1],c,0);assert bg[0]<=cam.EPS and bg[1]<=cam.EPS and bg[2]>=1-cam.EPS and bg[3]>=1-cam.EPS
        for b in ref:assert cam.safe(cam.project(b,c,20));geometry+=1
        for b,z in zip(synthetic,[40,40,50]):assert cam.project(b,c,z)==b;screen_tests+=1
        count+=1
    assert cam.sample(pr,pr['duration_frames']+10,r)==cam.sample(pr,pr['duration_frames'],r)
ok('all preset samples, coverage, reference geometry and terminal holds',count==488 and geometry==976 and screen_tests==1464)
for suf,axis,sgn in [('PAN-001',0,-1),('PAN-002',0,1),('PAN-003',1,-1),('PAN-004',1,1)]:
    pr=ps['MOT-CAM-'+suf];a=cam.sample(pr,0);b=cam.sample(pr,60);assert sgn*(b['center_xy'][axis]-a['center_xy'][axis])>0 and a['zoom']==b['zoom']==1.12
    assert sgn*(cam.project(ref[0],b,20)[axis]-cam.project(ref[0],a,20)[axis])<0
ok('pan directions and inverse scene movement',True)
ok('zoom endpoints',cam.sample(ps['MOT-CAM-ZOOM-001'],0)==cam.IDENTITY and cam.sample(ps['MOT-CAM-ZOOM-001'],60)['zoom']==1.06 and cam.sample(ps['MOT-CAM-ZOOM-002'],60)==cam.IDENTITY)
ctx=cam.context();cam.validate_plan(p,ps,ctx)
for s in p['scenes']:
    a=v[s['background_asset_id']];assert a['sha256']==s['background_sha256'];assert a['width']==1920 and a['height']==1080 if 'width' in a else True
if args.storyboard:
    sb=read(args.storyboard);assert sha(args.storyboard)==p['storyboard_source']['sha256']
    for s,o in zip(p['scenes'],sb['scenes']):
        assert s['scene_id']==o['scene_id'] and s['source_camera_intent']==o['learning_content']['camera']
        bg=next(l for l in o['layers'] if l['z']==0);assert bg['asset_id']==s['background_asset_id'] and bg['sha256']==s['background_sha256'] and bg['box']==[0,0,1,1]
        exp=[]
        for l in o['layers']:
            if l['z'] in (40,50):
                x,y,w,h=l['box'];exp.append(dict(slot_id=l['slot_id'],z=l['z'],text=l['text'],box_ltrb=[x,y,x+w,y+h]))
        assert s['screen_layers']==exp
    ok('exact original storyboard background and screen projection',True)
else:checks.append('original storyboard source comparison NOT_RUN (optional --storyboard not supplied)')
frames=protected=world_count=screen_count=nonidentity=0;min_margin=1;title_overlap=0;bg_count=0
for f in range(1350):
    r=cam.sample_pilot(p,ps,ctx,f);frames+=1;bg_count+=1;nonidentity+=r['camera']!=cam.IDENTITY
    for t in r['world']:
        world_count+=1;b=t['projected_bounds'];min_margin=min(min_margin,b[0],b[1],1-b[2],1-b[3])
        if t['opacity']>0:
            for s in r['screen']:
                a=s['projected_bounds'];title_overlap+=int(max(a[0],b[0])<min(a[2],b[2])-cam.EPS and max(a[1],b[1])<min(a[3],b[3])-cam.EPS)
    screen_count+=len(r['screen'])
    if 1050<=f<1200:
        assert r['camera']==cam.IDENTITY and r['audio_enabled'] is False and [t['asset_id'] for t in r['world']]==['CHAR-001-POSE-008','GFX-FRUIT-APPLE'];protected+=1
ok('1350 combined pilot frames and 150 protected frames',frames==1350 and protected==150 and title_overlap==0)
# Invalid cases. No blanket catch of unexpected internal errors.
negative=[]
def reject(name,fn):
    try:fn()
    except ValueError:negative.append(name);return
    raise AssertionError('not rejected: '+name)
reject('zoom below 1',lambda:cam.camera({'center_xy':[.5,.5],'zoom':.9}))
reject('zoom above max',lambda:cam.camera({'center_xy':[.5,.5],'zoom':1.2}))
reject('background gap',lambda:cam.camera({'center_xy':[.4,.5],'zoom':1}))
reject('nonfinite camera',lambda:cam.camera({'center_xy':[float('nan'),.5],'zoom':1}))
reject('unknown layer',lambda:cam.project(ref[0],cam.IDENTITY,99))
reject('inverted AABB',lambda:cam.project([.4,.2,.1,.6],cam.IDENTITY,20))
reject('unresolved focus',lambda:cam.sample(ps['MOT-CAM-FOCUS-001'],0))
reject('impossible focus envelope',lambda:cam.focus([.2,.2,.3,.3],[[.05,.05,.95,.95]]))
reject('focus envelope unsafe at identity',lambda:cam.focus([.2,.2,.3,.3],[[.02,.2,.4,.4]]))
reject('exclusive end frame',lambda:cam.sample_pilot(p,ps,ctx,1350))
def bad_plan(name,edit):
    q=copy.deepcopy(p);edit(q);reject(name,lambda:cam.validate_plan(q,ps,ctx))
bad_plan('camera clip in pause scene',lambda q:q['scenes'][4].update(camera_clip={'motion_id':'MOT-CAM-ZOOM-001','start_frame':1050,'end_frame_exclusive':1110}))
bad_plan('unknown preset',lambda q:q['scenes'][1]['camera_clip'].update(motion_id='UNKNOWN'))
bad_plan('wrong clip duration',lambda q:q['scenes'][1]['camera_clip'].update(end_frame_exclusive=299))
bad_plan('audio enabled',lambda q:q.update(audio_enabled=True))
bad_plan('wrong background bounds',lambda q:q['scenes'][0].update(background_box_ltrb=[0,0,.9,1]))
ok('15 invalid inputs rejected',len(negative)==15)
print(json.dumps(dict(status='PASS',visual_png_verified=282,audio_ids=404,presets=8,preset_samples=count,reference_geometry_samples=geometry,synthetic_screen_invariance_samples=screen_tests,pilot_frames=frames,pilot_foreground_geometry_samples=world_count,pilot_screen_samples=screen_count,pilot_background_samples=bg_count,pilot_nonidentity_frames=nonidentity,protected_frames=protected,minimum_pilot_margin_normalized=min_margin,title_aabb_overlap_pairs=title_overlap,focus_reference=resolved,negative_cases_rejected=negative,checks=checks,storyboard_comparison='PASS' if args.storyboard else 'NOT_RUN'),indent=2))
