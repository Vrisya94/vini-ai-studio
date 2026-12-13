#!/usr/bin/env python3
"""Read-only numerical object motion evaluator, standard library only. No rendering."""
import argparse, importlib.util, json, math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('char_motion_ref',ROOT/'02-character-motion/sample-character-motion.py')
ref=importlib.util.module_from_spec(spec);spec.loader.exec_module(ref)
IDENTITY={'translate_xy':[0,0],'scale':1,'rotation_deg':0,'opacity':1}
def need(ok,msg):
    if not ok:raise ValueError(msg)
def load(p):return json.loads(p.read_text())
def library():
    reg=load(ROOT/'04-object-motion/object-motion-register.json'); mapping=load(ROOT/'04-object-motion/object-motion-eligibility-mapping.json')
    return {r['motion_id']:load(ROOT/r['preset_path']) for r in reg['records']},{r['asset_id']:r for r in mapping['records']}
def interval(a,b):return type(a) is int and type(b) is int and 0<=a<b
def intersects(a,b,c,d):return max(a,c)<min(b,d)
def validate_group(g,p):
    need(p['scope']=='ordered_group_visibility','group preset required')
    ids=g['ordered_track_ids'];n=len(ids);a,b=g['start_frame'],g['end_frame_exclusive'];step=g['step_frames']
    need(p['min_members']<=n<=p['max_members'] and len(set(ids))==n,'group members')
    need(type(step) is int and step==p['step_frames'] and interval(a,b) and b-a==step*n,'group duration')
    return ids

def reveal(g,p,frame):
    ids=validate_group(g,p);need(type(frame) is int and frame>=0,'frame')
    return {i:int(frame>=g['start_frame']+j*g['step_frames']) for j,i in enumerate(ids)}
def validate_plan(plan,presets,assets):
    need(plan['fps']==30 and type(plan['total_frames']) is int and plan['total_frames']>0,'fps/frames')
    need(plan['audio_enabled'] is False and plan['optional_sfx_enabled'] is False and plan['music_enabled'] is False and plan['actual_outputs']==[] and plan['release_gate']=='BLOCKED','audio/release')
    p0,p1=plan['protected_pause_frames'];need(interval(p0,p1) and p1<=plan['total_frames'],'pause')
    cursor=0;scene_ids=set();track_ids=set()
    for sc in plan['scenes']:
        a,b=sc['start_frame'],sc['end_frame_exclusive'];need(interval(a,b) and a==cursor and sc['scene_id'] not in scene_ids,'scene coverage');cursor=b;scene_ids.add(sc['scene_id'])
        ns,ne=sc['narration_window_frames'];need(interval(ns,ne) and a<=ns<ne<=b and not intersects(ns,ne,p0,p1),'narration window')
        tracks={}
        for t in sc['tracks']:
            tid=t['track_id'];i=t['asset_id'];need(tid not in track_ids and i in assets,'track/asset');track_ids.add(tid);tracks[tid]=t
            r=assets[i];need(t['source_sha256']==r['source_sha256'] and t['repository_path']==r['repository_path'] and t['z']==20 and t['fit']=='contain','track provenance/fit')
            xy=t['slot_xywh'];need(len(xy)==4 and all(ref.number(v) for v in xy),'slot values');x,y,w,h=xy;need(w>0 and h>0 and x>=.05-1e-9 and y>=.05-1e-9 and x+w<=.95+1e-9 and y+h<=.95+1e-9,'slot safe area')
            c=t['motion_clip']
            if c is not None:
                mid=c['motion_id'];need(mid in presets and mid in r['eligible_motion_ids'],'preset eligibility');p=presets[mid];need(p['scope']=='whole_sprite','single preset required');ref.validate(p)
                s,f=c['start_frame'],c['end_frame_exclusive'];n=p['duration_frames'];need(interval(s,f) and a<=s<f<=b and ((f-s)%n==0 if p['playback']=='loop' else f-s==n),'clip duration')
                need(not intersects(s,f,p0,p1),'clip intersects pause')
                # A clip ending at pause boundary may snap terminal there; require identity at the final sample for protected scene conservatively.
                if intersects(a,b,p0,p1):need(False,'protected scene must be static')
        members=set();groupids=set()
        for g in sc['reveal_groups']:
            mid=g['motion_id'];need(mid in presets and g['group_id'] not in groupids,'group id');groupids.add(g['group_id']);p=presets[mid];ids=validate_group(g,p);s,f=g['start_frame'],g['end_frame_exclusive'];need(a<=s<f<=b and not intersects(a,b,p0,p1),'group scene/pause')
            for tid in ids:
                need(tid in tracks and tid not in members,'group membership');members.add(tid);t=tracks[tid];need(t['motion_clip'] is None and mid in assets[t['asset_id']]['eligible_motion_ids'],'group clip/eligibility')
            for j,tid in enumerate(ids):
                x,y,w,h=tracks[tid]['slot_xywh']
                for oid in ids[j+1:]:
                    X,Y,W,H=tracks[oid]['slot_xywh'];need(not (max(x,X)<min(x+w,X+W)-1e-9 and max(y,Y)<min(y+h,Y+H)-1e-9),'group slots overlap')
    need(cursor==plan['total_frames'],'scene end')
    return plan

def sample_validated(plan,presets,assets,frame):
    need(type(frame) is int and 0<=frame<plan['total_frames'],'project frame')
    sc=next(s for s in plan['scenes'] if s['start_frame']<=frame<s['end_frame_exclusive']); vis={}
    for g in sc['reveal_groups']:vis.update(reveal(g,presets[g['motion_id']],frame))
    out=[]
    for t in sc['tracks']:
        c=t['motion_clip'];tr=dict(IDENTITY)
        if c:
            p=presets[c['motion_id']];n=p['duration_frames'];local=max(0,min(frame,c['end_frame_exclusive'])-c['start_frame']);tr=ref.sample(p,local)
        if t['track_id'] in vis:tr['opacity']=vis[t['track_id']]
        r=assets[t['asset_id']];out.append({'track_id':t['track_id'],'asset_id':t['asset_id'],'transform':tr,'bounds_ltrb':ref.transformed_bounds(t['slot_xywh'],r['visible_size_px'],r['pivot_uv'],tr)})
    return {'frame':frame,'scene_id':sc['scene_id'],'tracks':out,'audio_enabled':False,'rendered':False,'release_gate':'BLOCKED'}
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('frame',type=int);a.add_argument('--plan',type=Path,default=ROOT/'04-object-motion/TEST-006-object-motion-plan.json');v=a.parse_args();p,m=library();plan=validate_plan(load(v.plan),p,m);print(json.dumps(sample_validated(plan,p,m,v.frame),indent=2))
