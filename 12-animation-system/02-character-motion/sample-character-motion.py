#!/usr/bin/env python3
"""Reference numerical sampler only. Standard library; no media, network, or writes."""
import argparse, json, math
from pathlib import Path
EASINGS = {"linear":lambda u:u,"smoothstep":lambda u:u*u*(3-2*u),"ease_in_quad":lambda u:u*u,"ease_out_quad":lambda u:1-(1-u)**2}
PROPS=("translate_xy","scale","rotation_deg","opacity")
def number(x): return type(x) in (int,float) and math.isfinite(x)
def state(k): return {p:k[p] for p in PROPS}
def validate(p):
    n=p['duration_frames']; keys=p['keyframes']
    if type(n) is not int or n<=0 or p['fps']!=30 or not math.isclose(p['duration_seconds'],n/30): raise ValueError('duration/fps')
    if p['playback'] not in ('once','loop') or p['end_behavior']!=('repeat' if p['playback']=='loop' else 'hold_terminal'): raise ValueError('playback')
    frames=[k['frame'] for k in keys]
    if len(keys)<2 or any(type(f) is not int for f in frames) or frames[0]!=0 or frames[-1]!=n or any(b<=a for a,b in zip(frames,frames[1:])): raise ValueError('frames')
    for i,k in enumerate(keys):
        if i==len(keys)-1:
            if k['easing_to_next'] is not None: raise ValueError('terminal easing')
        elif k['easing_to_next'] not in EASINGS: raise ValueError('easing')
        xy=k['translate_xy']; nums=[*xy,k['scale'],k['rotation_deg'],k['opacity']]
        if len(xy)!=2 or not all(number(v) for v in nums) or not 0<=k['opacity']<=1 or k['scale']<=0: raise ValueError('transform')
    if p['playback']=='loop' and state(keys[0])!=state(keys[-1]): raise ValueError('loop seam')
    return p

def sample(p,t):
    validate(p)
    if not number(t) or t<0: raise ValueError('nonnegative finite local frame required')
    n=p['duration_frames']; t=t%n if p['playback']=='loop' else min(t,n)
    keys=p['keyframes']
    if t==n: return state(keys[-1])
    for a,b in zip(keys,keys[1:]):
        if a['frame']<=t<b['frame']:
            u=EASINGS[a['easing_to_next']]((t-a['frame'])/(b['frame']-a['frame']))
            lerp=lambda x,y:x+(y-x)*u
            return {name:([lerp(x,y) for x,y in zip(a[name],b[name])] if name=='translate_xy' else lerp(a[name],b[name])) for name in PROPS}
    raise ValueError('unreachable frame')

def transformed_bounds(slot, visible_size, pivot_uv, transform, canvas=(1920,1080)):
    """AABB in normalized canvas; centered contain-fit and identity camera."""
    W,H=canvas; x,y,w,h=slot; sw,sh=visible_size; u,v=pivot_uv
    f=min(w*W/sw,h*H/sh); fw,fh=sw*f,sh*f
    X=x*W+(w*W-fw)/2; Y=y*H+(h*H-fh)/2
    px,py=X+u*fw,Y+v*fh
    angle=math.radians(transform['rotation_deg']); c,s=math.cos(angle),math.sin(angle)
    scale=transform['scale']; dx,dy=transform['translate_xy']
    pts=[]
    for xx,yy in ((X,Y),(X+fw,Y),(X,Y+fh),(X+fw,Y+fh)):
        xx,yy=(xx-px)*scale,(yy-py)*scale
        pts.append(((px+c*xx-s*yy)/W+dx,(py+s*xx+c*yy)/H+dy))
    return [min(x for x,y in pts),min(y for x,y in pts),max(x for x,y in pts),max(y for x,y in pts)]

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('preset',type=Path);parser.add_argument('frame',type=float);a=parser.parse_args()
    p=json.loads(a.preset.read_text());print(json.dumps({'motion_id':p['motion_id'],'local_frame':a.frame,'transform':sample(p,a.frame),'rendered':False,'release_gate':'BLOCKED'},indent=2))
