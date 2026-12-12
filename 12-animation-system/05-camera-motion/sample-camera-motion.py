#!/usr/bin/env python3
"""Numerical camera reference, standard library, no media or network."""
import argparse, hashlib, importlib.util, json, math, sys
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
EPS=1e-9
IDENTITY={'center_xy':[.5,.5],'zoom':1.0}
def need(ok,msg):
    if not ok: raise ValueError(msg)
def load(p): return json.loads(Path(p).read_text(encoding='utf8'))
def num(v): return type(v) in (int,float) and math.isfinite(v)
def box(b):
    need(isinstance(b,(list,tuple)) and len(b)==4 and all(num(v) for v in b) and b[0]<b[2] and b[1]<b[3],'invalid AABB')
    return b
def camera(c):
    xy=c['center_xy'];z=c['zoom'];need(len(xy)==2 and all(num(v) for v in xy) and num(z) and 1<=z<=1.12+EPS,'camera range')
    h=.5/z;need(all(h-EPS<=v<=1-h+EPS for v in xy),'background coverage')
    return c
def project(b,c,z_layer):
    box(b);camera(c);need(z_layer in (0,10,20,30,40,50),'unknown layer')
    if z_layer in (40,50):return list(b)
    x,y=c['center_xy'];z=c['zoom'];return [.5+(b[0]-x)*z,.5+(b[1]-y)*z,.5+(b[2]-x)*z,.5+(b[3]-y)*z]
def safe(b,margin=.05):
    return b[0]>=margin-EPS and b[1]>=margin-EPS and b[2]<=1-margin+EPS and b[3]<=1-margin+EPS
def union(bs):
    need(bool(bs),'empty required bounds');[box(b) for b in bs];return [min(b[0] for b in bs),min(b[1] for b in bs),max(b[2] for b in bs),max(b[3] for b in bs)]
def focus(target,required,zoom=1.12):
    """Resolve target center once against an explicit entire-clip envelope. No automatic zoom fallback."""
    box(target);need(num(zoom) and 1<=zoom<=1.12,'focus zoom');b=union([target,*required]);need(safe(b),'focus envelope unsafe at identity');h=.5/zoom;r=.45/zoom
    desired=[(target[0]+target[2])/2,(target[1]+target[3])/2];limits=[];center=[]
    for i in range(2):
        lo=max(h,b[i+2]-r);hi=min(1-h,b[i]+r);need(lo<=hi+EPS,'focus impossible: reduce zoom or reframe explicitly');limits.append([lo,hi]);center.append(min(hi,max(lo,desired[i])))
    c=camera({'center_xy':center,'zoom':zoom});need(safe(project(b,c,20)),'focus clipping');return {'camera':c,'desired_center_xy':desired,'feasible_center_ranges':limits,'required_envelope_ltrb':b,'center_constrained':any(abs(a-b)>EPS for a,b in zip(center,desired))}
def validate_preset(p):
    n=p['duration_frames'];need(type(n) is int and n>0 and p['fps']==30 and num(p['duration_seconds']) and abs(p['duration_seconds']-n/30)<EPS,'duration');need(p['playback']=='once' and p['end_behavior']=='hold_terminal','playback')
    ks=p['keyframes'];fs=[k['frame'] for k in ks];need(len(fs)>=2 and all(type(f) is int for f in fs) and fs[0]==0 and fs[-1]==n and all(a<b for a,b in zip(fs,fs[1:])),'keyframe order')
    need(p['scope'] in ('camera_transform','resolved_focus'),'scope')
    for j,k in enumerate(ks):
        need(k['easing_to_next'] in ('linear','smoothstep') if j<len(ks)-1 else k['easing_to_next'] is None,'easing')
        if p['scope']=='resolved_focus' and j==len(ks)-1:need(k['center_xy'] is None and k['zoom']==1.12,'focus endpoint')
        else:camera(k)
    return p
def sample(p,frame,resolved=None):
    validate_preset(p);need(num(frame) and frame>=0,'local frame');ks=[dict(k) for k in p['keyframes']];n=p['duration_frames'];t=min(frame,n)
    if p['scope']=='resolved_focus':
        need(resolved is not None,'focus must be resolved first');c=camera(resolved);need(abs(c['zoom']-ks[-1]['zoom'])<EPS,'focus zoom mismatch');ks[-1].update(c)
    if t==n:return camera({k:ks[-1][k] for k in ('center_xy','zoom')})
    for a,b in zip(ks,ks[1:]):
        if a['frame']<=t<b['frame']:
            u=(t-a['frame'])/(b['frame']-a['frame']);u=u*u*(3-2*u) if a['easing_to_next']=='smoothstep' else u
            # Interpolate affine offset and zoom, not center; preserves coverage and fixed envelope constraints.
            z=a['zoom']+(b['zoom']-a['zoom'])*u
            center=[(a['zoom']*x*(1-u)+b['zoom']*y*u)/z for x,y in zip(a['center_xy'],b['center_xy'])]
            return camera({'center_xy':center,'zoom':z})
    raise ValueError('unreachable')
def library():
    reg=load(ROOT/'05-camera-motion/camera-motion-register.json');out={}
    for r in reg['records']:
        path=ROOT/r['preset_path'];need(hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256'],'preset checksum');p=validate_preset(load(path));need(r['motion_id']==p['motion_id'] and p['motion_id'] not in out,'preset ID');out[p['motion_id']]=p
    return out
def import_ref(name,path):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def context():
    cs=import_ref('state05',ROOT/'03-expression-system/sample-character-state.py');ob=import_ref('object06',ROOT/'04-object-motion/sample-object-motion.py');cl=cs.load_library();op,oa=ob.library()
    cp=cs.validate(load(ROOT/'03-expression-system/TEST-006-character-state-plan.json'),cl);obj=ob.validate_plan(load(ROOT/'04-object-motion/TEST-006-object-motion-plan.json'),op,oa)
    return cs,ob,cl,op,oa,cp,obj

def validate_plan(p,presets,ctx):
    cs,ob,cl,op,oa,cp,obj=ctx
    need(p['fps']==30 and p['total_frames']==cp['total_frames']==obj['total_frames']==1350 and p['protected_pause_frames']==cp['protected_pause_frames']==obj['protected_pause_frames']==[1050,1200],'pilot timing')
    need(p['audio_enabled'] is False and p['optional_sfx_enabled'] is False and p['music_enabled'] is False and p['release_gate']=='BLOCKED' and p['actual_outputs']==[],'release/audio')
    need(len(p['scenes'])==len(obj['scenes'])==len(cp['states'])==6,'scenes')
    for s,o,c in zip(p['scenes'],obj['scenes'],cp['states']):
        for k in ('scene_id','start_frame','end_frame_exclusive','narration_audio_id','narration_window_frames'):need(s[k]==o[k] and s[k]==c[k],k)
        a,b=s['start_frame'],s['end_frame_exclusive'];need(s['base_camera']==IDENTITY,'pilot base camera');need(s['character_asset_id']==c['asset_id'] and s['object_track_ids']==[t['track_id'] for t in o['tracks']],'pilot references')
        need(s['background_box_ltrb']==[0,0,1,1],'background coverage contract');need(all(x['z'] in (40,50) and safe(box(x['box_ltrb'])) for x in s['screen_layers']),'screen layer bounds')
        clip=s['camera_clip']
        if clip:
            mid=clip['motion_id'];need(mid in presets and mid=='MOT-CAM-ZOOM-001','pilot preset scope');pr=presets[mid];x,y=clip['start_frame'],clip['end_frame_exclusive'];need(type(x) is int and type(y) is int and a<=x<y<=b and y-x==pr['duration_frames'],'clip range');need(not (x<1200 and y>1050) and not(a<1200 and b>1050),'protected pause');need(sample(pr,0)==IDENTITY,'clip initial discontinuity')
    return p

def sample_pilot(p,presets,ctx,frame):
    need(type(frame) is int and 0<=frame<p['total_frames'],'project frame');cs,ob,cl,op,oa,cp,obj=ctx;s=next(s for s in p['scenes'] if s['start_frame']<=frame<s['end_frame_exclusive']);c=s['base_camera'];clip=s['camera_clip']
    if clip and frame>=clip['start_frame']:c=sample(presets[clip['motion_id']],frame-clip['start_frame'])
    ch=cs.sample(cp,frame,cl);r=cl[0][ch['asset_id']];st=next(x for x in cp['states'] if x['state_id']==ch['state_id']);need(st['alignment_mode']=='step02_centered_contain','pilot fit');b=ob.ref.transformed_bounds(st['slot_xywh'],r['visible_size_px'],r['pivot_uv'],ch['transform']);world=[{'asset_id':ch['asset_id'],'bounds':b,'z':30,'opacity':ch['transform']['opacity']}]
    for t in ob.sample_validated(obj,op,oa,frame)['tracks']:world.append({'asset_id':t['asset_id'],'bounds':t['bounds_ltrb'],'z':20,'opacity':t['transform']['opacity']})
    for t in world:t['projected_bounds']=project(t['bounds'],c,t['z']);need(safe(t['projected_bounds']),'foreground outside safe area '+str(frame)) # also reserve hidden objects
    bg=project(s['background_box_ltrb'],c,0);need(bg[0]<=EPS and bg[1]<=EPS and bg[2]>=1-EPS and bg[3]>=1-EPS,'background gap')
    screens=[dict(t,projected_bounds=project(t['box_ltrb'],c,t['z'])) for t in s['screen_layers']];need(all(t['projected_bounds']==t['box_ltrb'] for t in screens),'screen changed')
    if 1050<=frame<1200:need(c==IDENTITY and [t['asset_id'] for t in world]==['CHAR-001-POSE-008','GFX-FRUIT-APPLE'],'pause')
    return {'frame':frame,'scene_id':s['scene_id'],'camera':c,'world':world,'screen':screens,'background_projected':bg,'audio_enabled':False,'rendered':False,'release_gate':'BLOCKED'}
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('frame',type=int);args=a.parse_args();ps=library();ctx=context();p=validate_plan(load(ROOT/'05-camera-motion/TEST-006-camera-motion-plan.json'),ps,ctx);print(json.dumps(sample_pilot(p,ps,ctx,args.frame),indent=2))
