#!/usr/bin/env python3
"""Unified dispatch to the original STEP 4/6/7/8 numerical evaluators. No rendering."""
import argparse, hashlib, importlib.util, json, math, sys
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'07-motion-timeline'
REGISTERS={'character':'02-character-motion/character-motion-register.json','object':'04-object-motion/object-motion-register.json','camera':'05-camera-motion/camera-motion-register.json','transition':'06-transitions/scene-transition-register.json'}
SCRIPTS={'character':'02-character-motion/sample-character-motion.py','object':'04-object-motion/sample-object-motion.py','camera':'05-camera-motion/sample-camera-motion.py','transition':'06-transitions/sample-scene-transition.py'}
COUNTS={'character':10,'object':10,'camera':8,'transition':8}
def need(ok,msg):
    if not ok:raise ValueError(msg)
def read(p):return json.loads(Path(p).read_text(encoding='utf8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def import_ref(name,path):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def build_index():
    records=[];sources={}
    for category,regpath in REGISTERS.items():
        reg=read(ROOT/regpath);sources[regpath]=sha(ROOT/regpath)
        script=SCRIPTS[category];sources[script]=sha(ROOT/script)
        need(len(reg['records'])==COUNTS[category],'register count')
        for r in reg['records']:
            path=ROOT/r['preset_path'];need(path.resolve().is_relative_to((ROOT/Path(regpath).parent/'presets').resolve()),'preset path')
            need(sha(path)==r['sha256'],'preset checksum');p=read(path)
            need(p['motion_id']==r['motion_id'] and p['duration_frames']==r['duration_frames'] and p['fps']==30 and p['release_gate']=='BLOCKED','register/preset mismatch')
            duration={'kind':'member_count_times_step','default_frames':p['duration_frames'],'min_frames':p['min_members']*p['step_frames'],'max_frames':p['max_members']*p['step_frames'],'step_frames':p['step_frames']} if p['scope']=='ordered_group_visibility' else {'kind':'fixed','frames':p['duration_frames']}
            records.append({'motion_id':p['motion_id'],'category':category,'title':r.get('title',r.get('name')),'version':p['version'],'scope':p['scope'],'fps':30,'duration':duration,'playback':p['playback'],'end_behavior':p['end_behavior'],'preset_path':r['preset_path'],'sha256':r['sha256'],'source_register':regpath,'evaluator_path':script,'approval':'Pending','runtime_status':'NOT_RUN','release_gate':'BLOCKED'})
    need(len(records)==len({r['motion_id'] for r in records})==36,'motion ID count/uniqueness')
    return {'document_id':'VINI-MOT-MASTER-INDEX-001','version':'1.0','stage':'TAHAP 26 — STEP 9','path_base':'12-animation-system/','counts':{'total':36,**COUNTS,'approved':0,'rendered':0},'source_sha256':sources,'records':records,'release_gate':'BLOCKED'}
def load_library():
    idx=read(DIR/'master-motion-index.json');need(idx==build_index(),'master index drift')
    mods={k:import_ref('ref09_'+k,ROOT/v) for k,v in SCRIPTS.items()};ps={}
    for r in idx['records']:
        p=read(ROOT/r['preset_path']);cat=r['category']
        if cat in ('character','object') and p['scope']=='whole_sprite':mods['character'].validate(p)
        elif cat=='object':
            need(p['scope']=='ordered_group_visibility' and p['min_members']==2 and p['max_members']==6 and p['step_frames']==30,'reveal contract')
        elif cat in ('camera','transition'):mods[cat].validate_preset(p)
        else:raise ValueError('unsupported preset')
        ps[r['motion_id']]=(r,p)
    return ps,mods

def resolve(lib,motion_id,local_frame,*,ordered_track_ids=None,focus_target=None,required_envelope=None):
    ps,mods=lib;need(motion_id in ps,'unknown Motion ID');need(type(local_frame) in (int,float) and math.isfinite(local_frame) and local_frame>=0,'invalid local frame')
    r,p=ps[motion_id];cat=r['category'];scope=p['scope']
    if scope=='ordered_group_visibility':
        need(type(local_frame) is int and isinstance(ordered_track_ids,list) and all(isinstance(x,str) and x for x in ordered_track_ids),'reveal members/frame required')
        g={'ordered_track_ids':ordered_track_ids,'start_frame':0,'end_frame_exclusive':len(ordered_track_ids)*p['step_frames'],'step_frames':p['step_frames']}
        result=mods['object'].reveal(g,p,local_frame)
    elif cat in ('character','object'):result=mods['character'].sample(p,local_frame)
    elif cat=='camera':
        c=None
        if scope=='resolved_focus':
            need(focus_target is not None and isinstance(required_envelope,list) and bool(required_envelope),'focus target and full-clip envelope required')
            c=mods['camera'].focus(focus_target,required_envelope)['camera']
        result=mods['camera'].sample(p,local_frame,c)
    else:result=mods['transition'].sample(p,local_frame)
    return {'motion_id':motion_id,'category':cat,'scope':scope,'local_frame':local_frame,'value':result,'rendered':False,'release_gate':'BLOCKED'}
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('motion_id');a.add_argument('local_frame',type=int);a.add_argument('--members',nargs='+');a.add_argument('--focus-target',nargs=4,type=float);a.add_argument('--required-envelope',nargs=4,type=float,action='append');v=a.parse_args();print(json.dumps(resolve(load_library(),v.motion_id,v.local_frame,ordered_track_ids=v.members,focus_target=v.focus_target,required_envelope=v.required_envelope),indent=2))
