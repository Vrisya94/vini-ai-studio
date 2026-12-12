#!/usr/bin/env python3
"""Read-only numerical transition evaluator. No pixels, audio or network."""
import argparse, hashlib, importlib.util, json, math, sys
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'06-transitions'
MODES={'CUT-001':('cut',0),'FADE-001':('fade_in',15),'FADE-002':('fade_out',15),'CROSSFADE-001':('crossfade',15),'SLIDE-001':('slide_left',15),'SLIDE-002':('slide_right',15),'WIPE-001':('wipe_left_to_right',15),'DIP-001':('dip_to_color',18)}
CREAM='#FFF4E0'
def need(b,msg):
    if not b:raise ValueError(msg)
def read(p):return json.loads(Path(p).read_text(encoding='utf8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def num(v):return type(v) in (int,float) and math.isfinite(v)
def frame(v):return type(v) is int and v>=0
def validate_preset(p):
    m=p['motion_id'];need(m.startswith('MOT-TRANS-') and m[10:] in MODES,'motion ID');mode,n=MODES[m[10:]]
    need(p['composition_mode']==mode and type(p['duration_frames']) is int and p['duration_frames']==n and p['fps']==30 and num(p['duration_seconds']) and abs(p['duration_seconds']-n/30)<1e-9,'mode/duration')
    scope='boundary' if not n else 'scene_edge' if mode.startswith('fade_') else 'incoming_head'
    policy='single_current_screen' if not n else 'fade_complete_scene' if mode.startswith('fade_') else 'hide_screen_during_effect'
    need(p['scope']==scope and p['screen_policy']==policy and p['playback']=='once' and p['end_behavior']=='hold_terminal' and p['audio_trigger'] is False and p['approval']=='Pending' and p['rendered'] is False and p['release_gate']=='BLOCKED','policy')
    need(p['color_hex']==(CREAM if mode in ('fade_in','fade_out','dip_to_color') else None),'color')
    k=p['keyframes'];fs=[x['frame'] for x in k];vs=[x['progress'] for x in k]
    need(bool(k) and all(frame(f) for f in fs) and fs[0]==0 and fs[-1]==n and all(a<b for a,b in zip(fs,fs[1:])),'keyframe range')
    need(all(num(v) and 0<=v<=1 for v in vs) and all(a<=b for a,b in zip(vs,vs[1:])) and vs[-1]==1,'progress')
    need(all(x['easing_to_next'] in ('linear','smoothstep') for x in k[:-1]) and k[-1]['easing_to_next'] is None,'easing')
    if n:need(vs[0]==0 and fs[-2]==n-1 and vs[-2]==1,'last exported frame must be terminal')
    else:need(len(k)==1,'cut keyframe')
    return p

def progress(p,f):
    validate_preset(p);need(num(f) and f>=0,'local frame');k=p['keyframes'];n=p['duration_frames'];t=min(f,n)
    if t==n:return 1.0
    for a,b in zip(k,k[1:]):
        if a['frame']<=t<b['frame']:
            u=(t-a['frame'])/(b['frame']-a['frame']);u=u*u*(3-2*u) if a['easing_to_next']=='smoothstep' else u
            return a['progress']+(b['progress']-a['progress'])*u
    raise ValueError('unreachable')

def sample(p,f):
    """Return composition commands. A=outgoing, B=incoming/current. Opaque color weights sum to 1."""
    t=progress(p,f);m=p['composition_mode'];w=None;rects=[]
    # rect=[source, normalized translated canvas rect, normalized output clip]. All rectangles half-open.
    full=[0,0,1,1]
    if m=='cut':w={'B':1.0}
    elif m=='fade_in':w={'B':t,'color':1-t}
    elif m=='fade_out':w={'A':1-t,'color':t}
    elif m=='crossfade':w={'A':1-t,'B':t}
    elif m=='dip_to_color':w={'A':max(0,1-2*t),'B':max(0,2*t-1),'color':1-abs(2*t-1)}
    elif m=='slide_left':rects=[['A',[-t,0,1-t,1],[0,0,1-t,1]],['B',[1-t,0,2-t,1],[1-t,0,1,1]]]
    elif m=='slide_right':rects=[['B',[t-1,0,t,1],[0,0,t,1]],['A',[t,0,1+t,1],[t,0,1,1]]]
    elif m=='wipe_left_to_right':rects=[['B',full,[0,0,t,1]],['A',full,[t,0,1,1]]]
    return dict(motion_id=p['motion_id'],progress=t,mode=m,weights=w,rectangles=rects,color_hex=p['color_hex'],screen_policy=p['screen_policy'],audio_trigger=False,rendered=False)

def overlap(a,b):return a[0]<b[1] and b[0]<a[1]
def validate_window(p,start,end,scene,protected,narration,reviewed_nonessential=False):
    """Numerical timing guard for a candidate. Explicit review flag is not release authorization."""
    validate_preset(p);n=p['duration_frames'];a,b=scene
    need(all(frame(v) for v in [start,end,a,b]) and a<b and a<=start<=end<=b and end-start==n,'clip timing')
    if not n:
        need(start==a and not any(x<=start<y for x,y in protected),'cut boundary/protected');return
    need(reviewed_nonessential is True,'nonessential window review required')
    need(not any(overlap((start,end),r) for r in [*protected,*narration]),'protected/narration overlap')
    if p['composition_mode']=='fade_out':need(end==b,'fade out tail')
    else:need(start==a,'incoming head')

def library():
    reg=read(DIR/'scene-transition-register.json');ps={}
    for r in reg['records']:
        path=ROOT/r['preset_path'];need(path.resolve().is_relative_to((DIR/'presets').resolve()),'preset path');need(sha(path)==r['sha256'],'preset checksum');p=validate_preset(read(path));mid=p['motion_id'];need(mid==r['motion_id'] and mid not in ps and p['duration_frames']==r['duration_frames'] and p['composition_mode']==r['composition_mode'],'register mismatch');ps[mid]=p
    need(set(ps)=={'MOT-TRANS-'+m for m in MODES},'incomplete library');return ps

def context():
    spec=importlib.util.spec_from_file_location('cam07',ROOT/'05-camera-motion/sample-camera-motion.py');cam=importlib.util.module_from_spec(spec);spec.loader.exec_module(cam)
    ps=cam.library();ctx=cam.context();p=cam.validate_plan(read(ROOT/'05-camera-motion/TEST-006-camera-motion-plan.json'),ps,ctx)
    return cam,ps,ctx,p

def validate_plan(p,ps,ctx):
    cam,cp,cctx,cplan=ctx
    need(p['test_id']=='TEST-006' and p['fps']==30 and p['total_frames']==1350 and p['duration_extension_frames']==0 and p['protected_pause_frames']==[1050,1200],'pilot timeline')
    need(p['status']=='Plan Only' and p['release_gate']=='BLOCKED' and p['actual_outputs']==[] and all(p[k] is False for k in ('audio_enabled','optional_sfx_enabled','music_enabled')),'release/audio')
    reg=read(DIR/'scene-transition-register.json');need(p['source_sha256']==reg['source_sha256'] and all(sha(ROOT.parent/k)==h for k,h in p['source_sha256'].items()),'source integrity')
    sc=[{k:s[k] for k in ('scene_id','start_frame','end_frame_exclusive','narration_audio_id','narration_window_frames')} for s in cplan['scenes']];need(p['scenes']==sc,'source timeline')
    need(p['storyboard_source']==cplan['storyboard_source'],'storyboard provenance')
    uni=read(ROOT.parent/'05-audio/06-audio-production/templates/TEST-006-unified-production-plan.json');need(p['audio_cues']==uni['cues'] and all(x['enabled'] is False and x['actual_file'] is None for x in p['audio_cues']),'audio cue mutation')
    b=p['boundaries'];need(len(b)==5,'boundary count')
    for i,(a,s,x) in enumerate(zip(sc,sc[1:],b)):
        f=s['start_frame'];need(x==dict(boundary_id=f'BOUNDARY-{i+1:03d}',from_scene_id=a['scene_id'],to_scene_id=s['scene_id'],frame=f,source_transition='cut',motion_id='MOT-TRANS-CUT-001',duration_frames=0,protected_answer_boundary=f==1200),'fixed pilot cut')
        validate_window(ps[x['motion_id']],f,f,[f,s['end_frame_exclusive']],[p['protected_pause_frames']],[])
    clips=p['transition_clips'];need(clips==[dict(clip_id='TRANS-CLIP-001',motion_id='MOT-TRANS-FADE-002',scene_id='SCENE-006',from_scene_id='SCENE-006',to_scene_id=None,start_frame=1335,end_frame_exclusive=1350,color_hex=CREAM)],'pilot ending fade only')
    validate_window(ps[clips[0]['motion_id']],1335,1350,[1200,1350],[p['protected_pause_frames']],[s['narration_window_frames'] for s in sc],True)
    return p

def sample_pilot(p,ps,ctx,f):
    need(frame(f) and f<p['total_frames'],'project frame');cam,cp,cctx,cplan=ctx
    base=cam.sample_pilot(cplan,cp,cctx,f);clip=next((c for c in p['transition_clips'] if c['start_frame']<=f<c['end_frame_exclusive']),None)
    effect=sample(ps[clip['motion_id']],f-clip['start_frame']) if clip else sample(ps['MOT-TRANS-CUT-001'],0)
    if 1050<=f<1200:need(clip is None and base['scene_id']=='SCENE-005','pause integrity')
    # Single source reference: fade-out A is current full scene, cut B is current full scene.
    return dict(frame=f,scene_id=base['scene_id'],source_frames={'A' if clip else 'B':f},boundary=next((b['boundary_id'] for b in p['boundaries'] if b['frame']==f),None),effect=effect,base=base,audio_enabled=False,rendered=False,release_gate='BLOCKED')
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('frame',type=int);args=a.parse_args();ps=library();ctx=context();p=validate_plan(read(DIR/'TEST-006-transition-plan.json'),ps,ctx);print(json.dumps(sample_pilot(p,ps,ctx,args.frame),indent=2))
