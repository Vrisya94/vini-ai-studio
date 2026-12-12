#!/usr/bin/env python3
"""Read-only numerical checks of STEP 4 package. No rendering or network."""
import sys, json, math, hashlib, copy, importlib.util
from pathlib import Path
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parents[1]; folder=root/'02-character-motion'
spec=importlib.util.spec_from_file_location('sampler',folder/'sample-character-motion.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def load(path):return json.loads(path.read_text())
def check(c,msg):
    if not c:raise ValueError(msg)
reg=load(folder/'character-motion-register.json'); mapping=load(folder/'kaysan-motion-mapping.json'); plan=load(folder/'TEST-006-character-motion-plan.json')
P={}; tests=[]; samples=0; geometry_samples=0
I={'translate_xy':[0,0],'scale':1,'rotation_deg':0,'opacity':1}
for r in reg['records']:
    path=root/r['preset_path'];check(hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256'],'preset hash');p=load(path);m.validate(p)
    check(p['motion_id']==r['motion_id'] and p['motion_id'] not in P,'motion ID');P[p['motion_id']]=p
    n=p['duration_frames'];check(p['approval_status']=='Pending' and p['release_gate']=='BLOCKED','gate')
    for key in p['keyframes']:
        check(m.sample(p,key['frame'])==m.state(key),'exact keyframe')
    for t in range(n+1):
        s=m.sample(p,t);check(0<=s['opacity']<=1 and s['scale']>0 and all(math.isfinite(x) for x in [*s['translate_xy'],s['scale'],s['rotation_deg'],s['opacity']]),'finite range');samples+=1
    if p['playback']=='loop':check(m.sample(p,n+15)==m.sample(p,15),'repeat');check(m.sample(p,n)==m.sample(p,0),'seam')
    else:check(m.sample(p,n+10)==m.state(p['keyframes'][-1]),'terminal hold')
    check(m.sample(p,n/2)==m.sample(p,n/2),'seek deterministic')
    for aid in p['eligible_asset_ids']:
        a=next(x for x in mapping['records'] if x['asset_id']==aid);check(p['motion_id'] in a['eligible_preset_ids'],'reciprocal mapping')
        for t in range(n+1):
            b=m.transformed_bounds([.08,.25,.40,.65],a['visible_size_px'],a['pivot_uv'],m.sample(p,t));geometry_samples+=1
            if not p['allow_offscreen_during_motion']:
                check(min(b[:2])>=.05-1e-8 and max(b[2:])<=.95+1e-8,'sample slot safe area')
        if 'ENTER' in p['motion_id'] or 'EXIT' in p['motion_id']:
            t=0 if 'ENTER' in p['motion_id'] else n;b=m.transformed_bounds([.08,.25,.40,.65],a['visible_size_px'],a['pivot_uv'],m.sample(p,t));check(b[2]<=0 or b[0]>=1,'offscreen endpoint')
check(len(P)==10 and sum(p['playback']=='loop' for p in P.values())==2,'counts');tests+=['10 preset hashes and schemas','exact keyframes, finite samples, loop seams and terminal hold','reciprocal eligibility, sample slot bounds and offscreen endpoints']
check(len(mapping['records'])==10 and len({a['asset_id'] for a in mapping['records']})==10,'mapping counts')
for a in mapping['records']:
    check(set(a['eligible_preset_ids'])=={k for k,p in P.items() if a['asset_id'] in p['eligible_asset_ids']},'reverse mapping');check(set(a['recommended_preset_ids'])<=set(a['eligible_preset_ids']),'recommended subset')
check([s['start_frame'] for s in plan['scenes']]+[plan['scenes'][-1]['end_frame_exclusive']]==[0,150,360,660,960,1200,1350],'scene boundaries')
for s in plan['scenes']:
    last=s['start_frame'];check(not s['audio_enabled'] and s['otherwise']=='static_identity','audio or static')
    for c in s['motion_clips']:
        p=P[c['motion_id']];a,b=c['start_frame'],c['end_frame_exclusive'];n=p['duration_frames'];check(last<=a<b<=s['end_frame_exclusive'],'clip bounds');last=b
        check(b<=1050 or a>=1200,'protected pause');check(s['asset_id'] in p['eligible_asset_ids'],'pilot eligible')
        check((b-a)%n==0 if p['playback']=='loop' else b-a==n,'clip length');check(m.sample(p,0)==I and m.sample(p,b-a)==I,'identity boundary continuity')
check(plan['protected_pause_frames']==[1050,1200] and not plan['optional_sfx_enabled'] and not plan['music_enabled'],'quiet pause');tests+=['mapping counts and reverse lookup','pilot boundaries, eligibility, duration and pause']
# Deliberate invalid input checks.
p=next(iter(P.values()))
for mutate in [lambda q:q['keyframes'][1].update(frame=0),lambda q:q['keyframes'][0].update(opacity=2),lambda q:q['keyframes'][0].update(easing_to_next='unknown'),lambda q:q['keyframes'][-1].update(scale=1.1)]:
    q=copy.deepcopy(p);mutate(q)
    try:m.validate(q)
    except ValueError:pass
    else:raise ValueError('invalid preset accepted')
try:m.sample(p,-1)
except ValueError:pass
else:raise ValueError('negative frame accepted')
tests+=['five malformed input cases rejected']
print(json.dumps({'status':'PASS','presets':len(P),'frame_state_samples':samples,'geometry_samples':geometry_samples,'checks':tests,'visual_alignment':'NOT_RUN','rendered':False,'release_gate':'BLOCKED'},indent=2))
