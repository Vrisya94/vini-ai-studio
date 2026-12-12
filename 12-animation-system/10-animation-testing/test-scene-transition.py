#!/usr/bin/env python3
"""Read-only validation on a compatible environment; never authorizes release."""
import argparse,copy,importlib.util,json,math,sys
from pathlib import Path
sys.dont_write_bytecode=True
ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,required=True);ap.add_argument('--storyboard',type=Path);a=ap.parse_args();root=a.root;B=root/'12-animation-system';C=B/'06-transitions'
spec=importlib.util.spec_from_file_location('trans08',C/'sample-scene-transition.py');t=importlib.util.module_from_spec(spec);spec.loader.exec_module(t)
checks=[];negative=[]
def ok(name,cond):
    if not cond:raise AssertionError(name)
    checks.append(name)
def reject(name,fn):
    try:fn()
    except ValueError:negative.append(name);return
    raise AssertionError('not rejected: '+name)
vis=t.read(root/'10-asset-index/master-asset-index.json')['assets'];ok('282 original PNG hashes',len(vis)==len({r['id'] for r in vis})==282 and all(t.sha(root/r['repository_path'])==r['sha256'] for r in vis))
audio=t.read(root/'05-audio/audio-asset-index.json')['records'];ok('404 planned audio IDs',len(audio)==len({r['audio_id'] for r in audio})==404 and all(r['status']=='Planned' and r['files']==[] for r in audio))
ps=t.library();ctx=t.context();p=t.validate_plan(t.read(C/'TEST-006-transition-plan.json'),ps,ctx);ok('8 unique presets and source hashes',len(ps)==8)
bm=t.read(C/'scene-boundary-mapping.json');ok('boundary mapping',bm['records']==p['boundaries'] and bm['source_sha256']==p['source_sha256'] and bm['ending']['frame']==1350)
if a.storyboard:
    sb=t.read(a.storyboard);ok('storyboard hash and transition intent',t.sha(a.storyboard)==p['storyboard_source']['sha256'] and [s['learning_content']['transition'] for s in sb['scenes']]==['cut']*5+['fade to cream'] and all([round(s['start_seconds']*30),round(s['end_seconds']*30)]==[q['start_frame'],q['end_frame_exclusive']] for s,q in zip(sb['scenes'],p['scenes'])))
count=grid=0
for pr in ps.values():
    n=pr['duration_frames'];prev=-1
    for f in range(n+1):
        s=t.sample(pr,f);v=s['progress'];assert prev<=v<=1;prev=v;count+=1
        if s['weights'] is not None:assert all(0<=v<=1 for v in s['weights'].values()) and abs(sum(s['weights'].values())-1)<1e-9
        else:
            rects=s['rectangles'];assert abs(sum(r[2][2]-r[2][0] for r in rects)-1)<1e-9
            for _,dst,clip in rects:
                assert 0<=clip[0]<=clip[2]<=1 and dst[0]<=clip[0]+1e-9 and dst[2]>=clip[2]-1e-9
            for j in range(101):
                x=(j+.5)/101;assert sum(r[2][0]<=x<r[2][2] for r in rects)==1;grid+=1
        assert s['audio_trigger'] is False
    if n:assert t.sample(pr,n-1)==t.sample(pr,n)==t.sample(pr,n+20)
    if pr['composition_mode']=='dip_to_color':assert t.sample(pr,8)['weights']['color']==t.sample(pr,9)['weights']['color']==1
ok('preset keyframe samples, terminal hold and partition coverage',True)
# Candidate window checks, independent of fixed pilot.
for mid,pr in ps.items():
    n=pr['duration_frames'];s=100-n if pr['composition_mode']=='fade_out' else 0;t.validate_window(pr,s,s+n,[0,100],[[60,80]],[[30,50]],True)
ok('eight synthetic timing windows',True)
frames=pause=fade=cuts=0
for f in range(1350):
    s=t.sample_pilot(p,ps,ctx,f);frames+=1;cuts+=s['boundary'] is not None
    assert s['audio_enabled'] is False and s['source_frames']==({'A':f} if f>=1335 else {'B':f})
    if f>=1335:assert s['effect']['mode']=='fade_out';fade+=1
    else:assert s['effect']['mode']=='cut'
    if 1050<=f<1200:
        assert s['scene_id']=='SCENE-005' and s['effect']['weights']=={'B':1.0} and s['boundary'] is None and s['base']['camera']=={'center_xy':[.5,.5],'zoom':1.0} and [x['asset_id'] for x in s['base']['world']]==['CHAR-001-POSE-008','GFX-FRUIT-APPLE'];pause+=1
    if f==1200:assert s['scene_id']=='SCENE-006' and s['boundary']=='BOUNDARY-005'
    if f==1349:assert s['effect']['weights']=={'A':0.0,'color':1.0}
ok('all 1350 pilot frames, five cuts, 15 fade, 150 protected', (frames,cuts,fade,pause)==(1350,5,15,150))
pr=ps['MOT-TRANS-FADE-002'];cross=ps['MOT-TRANS-CROSSFADE-001']
reject('negative local frame',lambda:t.sample(pr,-1));reject('nonfinite local frame',lambda:t.sample(pr,float('nan')))
reject('end exclusive',lambda:t.sample_pilot(p,ps,ctx,1350))
reject('wrong duration',lambda:t.validate_window(pr,86,100,[0,100],[],[],True))
reject('protected overlap',lambda:t.validate_window(pr,85,100,[0,100],[[90,100]],[],True))
reject('narration overlap',lambda:t.validate_window(cross,0,15,[0,100],[],[[10,20]],True))
reject('unreviewed window',lambda:t.validate_window(cross,0,15,[0,100],[],[],False))
reject('non-head crossfade',lambda:t.validate_window(cross,1,16,[0,100],[],[],True))
reject('non-tail fade',lambda:t.validate_window(pr,80,95,[0,100],[],[],True))
reject('cut inside protected pause',lambda:t.validate_window(ps['MOT-TRANS-CUT-001'],10,10,[10,100],[[0,20]],[]))
def bad(name,edit):
    q=copy.deepcopy(p);edit(q);reject(name,lambda:t.validate_plan(q,ps,ctx))
bad('early answer boundary',lambda q:q['boundaries'][-1].update(frame=1199))
bad('overlap narration fade',lambda q:q['transition_clips'][0].update(start_frame=1334))
bad('extend runtime',lambda q:q.update(total_frames=1365))
bad('activate audio',lambda q:q.update(audio_enabled=True))
bad('alter source narration',lambda q:q['scenes'][0].update(narration_window_frames=[0,138]))
bad('activate optional cue',lambda q:q['audio_cues'][-1].update(enabled=True))
q=copy.deepcopy(pr);q['keyframes'][-2]['progress']=.9;reject('incomplete last frame',lambda:t.validate_preset(q))
ok('17 invalid cases rejected',len(negative)==17)
print(json.dumps(dict(status='PASS',visual_png_verified=282,audio_ids=404,presets=8,preset_samples=count,partition_point_samples=grid,synthetic_timing_windows=8,pilot_frames=frames,boundaries=cuts,fade_frames=fade,protected_frames=pause,negative_cases_rejected=negative,checks=checks,storyboard_comparison='PASS' if a.storyboard else 'NOT_RUN',rendered=False,release_gate='BLOCKED'),indent=2))
