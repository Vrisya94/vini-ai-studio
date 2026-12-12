#!/usr/bin/env python3
"""Reference state resolver and geometry; no rendering, network or media writes."""
import argparse, json, math, importlib.util, sys
sys.dont_write_bytecode=True
from pathlib import Path
HERE=Path(__file__).resolve().parent

def read(p): return json.loads(p.read_text(encoding='utf8'))
def require(ok,msg):
    if not ok: raise ValueError(msg)
def integer(n):return type(n) is int
def finite(n):return type(n) in (float,int) and math.isfinite(n)
def interval(a,b): return integer(a) and integer(b) and 0<=a<b
def overlaps(a,b,c,d):return a<d and c<b

def load_library(directory=HERE):
    directory=Path(directory)
    assets={r['asset_id']:r for f in ('character-pose-register.json','expression-register.json') for r in read(directory/f)['records']}
    groups={r['group_id']:r for r in read(directory/'pose-alignment.json')['groups']}
    transitions={(r['from_asset_id'],r['to_asset_id']):r for r in read(directory/'pose-expression-transition-mapping.json')['records']}
    presets={p['motion_id']:p for f in (directory.parent/'02-character-motion/presets').glob('*.json') for p in [read(f)]}
    spec=importlib.util.spec_from_file_location('motion04',directory.parent/'02-character-motion/sample-character-motion.py'); module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return assets,groups,transitions,presets,module

def fit(asset,group,slot,mode,canvas=(1920,1080)):
    require(len(slot)==4 and all(finite(v) for v in slot),'invalid slot')
    x,y,w,h=slot; require(x>=0 and y>=0 and w>0 and h>0 and x+w<=1+1e-12 and y+h<=1+1e-12,'slot out of canvas')
    W,H=canvas; X,Y,Wslot,Hslot=x*W,y*H,w*W,h*H; sw,sh=asset['visible_size_px']; ratio=sw/sh
    if mode=='step02_centered_contain':height=min(Hslot,Wslot/ratio);width=height*ratio;left=X+(Wslot-width)/2;top=Y+(Hslot-height)/2
    elif mode=='common_visible_height':
        require(asset['asset_id'] in group['asset_ids'],'wrong alignment group')
        height=min(Hslot,Wslot/group['max_visible_aspect_ratio']);width=height*ratio;left=X+(Wslot-width)/2;top=Y+Hslot-height if group['anchor_policy']=='bottom_center' else Y+(Hslot-height)/2
    else: raise ValueError('unknown alignment mode')
    u,v=asset['pivot_uv'];return {'fitted_rect_px':[left,top,width,height],'pivot_px':[left+width*u,top+height*v],'source_scale':height/sh,'upscale_warning':height/sh>1,'alignment_review':'NOT_RUN'}

def validate(plan,lib):
    assets,groups,trans,presets,mod=lib; require(plan['fps']==30 and integer(plan['total_frames']) and plan['total_frames']>0,'fps/duration')
    pa,pb=plan['protected_pause_frames'];require(interval(pa,pb) and pb<=plan['total_frames'],'pause')
    require(plan['optional_sfx_enabled'] is False and plan['music_enabled'] is False,'audio disabled')
    states=plan['states'];require(bool(states),'empty states');end=0;prev=None; ids=set()
    for s in states:
        a,b=s['start_frame'],s['end_frame_exclusive']; require(interval(a,b) and a==end and b<=plan['total_frames'],'gap/overlap/range');end=b
        require(s['state_id'] not in ids,'duplicate state');ids.add(s['state_id']);require(s['asset_id'] in assets,'unknown asset');r=assets[s['asset_id']]
        fit(r,groups[r['alignment_group']],s['slot_xywh'],s['alignment_mode']);require(s['audio_enabled'] is False and s.get('actual_audio') is None,'audio disabled')
        require(not(pa<=a<pb),'state switch during pause')
        if prev is None:require(s['transition_in']=='initial','first transition')
        else:
            context='scene_boundary' if s['scene_id']!=prev['scene_id'] else 'in_scene_static_cut';require(s['transition_in']==context,'context mismatch')
            p=assets[prev['asset_id']]; samegroup=p['alignment_group']==r['alignment_group'];sameasset=p['asset_id']==r['asset_id']
            if context=='in_scene_static_cut':
                require(not sameasset,'merge identical state instead of redundant cut');require((p['asset_id'],r['asset_id']) in trans and context in trans[(p['asset_id'],r['asset_id'])]['allowed_contexts'],'cut not eligible');require(not prev['motion_clips'] and not s['motion_clips'],'in-scene cut needs static states');require(s['slot_xywh']==prev['slot_xywh'] and s['alignment_mode']==prev['alignment_mode'],'in-scene reframe forbidden')
            if not samegroup or p['representation']!=r['representation']:require(context=='scene_boundary' and s['explicit_reframe'] is True,'explicit scene reframe required')
        last=a
        for c in s['motion_clips']:
            ca,cb=c['start_frame'],c['end_frame_exclusive'];require(interval(ca,cb) and a<=ca<cb<=b and ca>=last,'invalid/overlapping clip'); require(not overlaps(ca,cb,pa,pb),'motion during protected pause');require(c['motion_id'] in r['eligible_preset_ids'] and c['motion_id'] in presets,'ineligible preset')
            p=presets[c['motion_id']];require(c['version']==p['version'],'preset version');mod.validate(p);duration=p['duration_frames']; require((cb-ca)%duration==0 if p['playback']=='loop' else cb-ca==duration,'clip duration')
            # STEP 5 state resolver intentionally supports identity-return clips only; other presets remain STEP 4 assets.
            identity={'translate_xy':[0,0],'scale':1,'rotation_deg':0,'opacity':1};require(mod.sample(p,0)==identity and mod.sample(p,duration)==identity,'non-identity clip requires future explicit visibility/terminal-state contract');last=cb
        prev=s
    require(end==plan['total_frames'],'incomplete project'); return plan

def sample(plan,frame,lib):
    require(integer(frame) and 0<=frame<plan['total_frames'],'frame outside project');assets,groups,trans,presets,mod=lib
    s=next(s for s in plan['states'] if s['start_frame']<=frame<s['end_frame_exclusive']);r=assets[s['asset_id']]
    transform={'translate_xy':[0,0],'scale':1,'rotation_deg':0,'opacity':1};motion_id=None
    for c in s['motion_clips']:
        if c['start_frame']<=frame<c['end_frame_exclusive']:
            motion_id=c['motion_id'];transform=mod.sample(presets[motion_id],frame-c['start_frame']);break
    return {'frame':frame,'state_id':s['state_id'],'asset_id':r['asset_id'],'representation':r['representation'],'motion_id':motion_id,'transform':transform,'geometry':fit(r,groups[r['alignment_group']],s['slot_xywh'],s['alignment_mode']),'audio_enabled':False,'rendered':False,'release_gate':'BLOCKED'}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('plan',type=Path);p.add_argument('frame',type=int);a=p.parse_args();lib=load_library();plan=validate(read(a.plan),lib);print(json.dumps(sample(plan,a.frame,lib),indent=2))
