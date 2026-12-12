#!/usr/bin/env python3
"""Read-only STEP 5 numerical tests. Python standard library only."""
import argparse,copy,hashlib,importlib.util,json,math,sys
from pathlib import Path
sys.dont_write_bytecode=True
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);args=p.parse_args();root=args.root.resolve();base=root/'12-animation-system';d=base/'03-expression-system'
def read(p):return json.loads(p.read_text(encoding='utf8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(v,m):
    if not v:raise ValueError(m)
spec=importlib.util.spec_from_file_location('state05',d/'sample-character-state.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
lib=m.load_library(d);assets,groups,trans,presets,mod=lib
plan=read(d/'TEST-006-character-state-plan.json');pose=read(d/'character-pose-register.json');exp=read(d/'expression-register.json');original=read(base/'02-character-motion/TEST-006-character-motion-plan.json');source=read(root/'10-asset-index/master-asset-index.json');audio=read(root/'05-audio/audio-asset-index.json');oldreg={r['asset_id']:r for r in read(base/'01-motion-assets/motion-asset-register.json')['records']};bounds={r['asset_id']:r for r in read(base/'01-motion-assets/alpha-bounds-index.json')['records']};pivots={r['asset_id']:r for r in read(base/'01-motion-assets/anchor-pivot-mapping.json')['records']};oldmap={r['asset_id']:r for r in read(base/'02-character-motion/kaysan-motion-mapping.json')['records']};checks=[]
check(len(source['assets'])==282 and len({r['id'] for r in source['assets']})==282 and len(audio['records'])==404 and len({r['audio_id'] for r in audio['records']})==404,'inventory');check(all(sha(root/r['repository_path'])==r['sha256'] for r in source['assets']),'PNG checksum');checks.append('282 PNG and 404 Audio IDs')
for s,h in pose['source_sha256'].items():check(sha(root/s)==h,'source digest '+s)
check(pose['source_sha256']==exp['source_sha256']==plan['source_sha256'],'provenance');checks.append('source SHA-256')
check(len(pose['records'])==9 and len(exp['records'])==5 and len(assets)==14,'register counts')
for i,r in assets.items():
 o=oldreg[i];check(r['source_sha256']==o['sha256'] and r['repository_path']==o['repository_path'] and r['visible_size_px']==o['visible_size_px'] and r['source_size_px']==o['source_size_px'] and r['alpha_nonzero_bbox_ltrb']==bounds[i]['alpha_nonzero_bbox_ltrb'] and r['pivot_uv']==pivots[i]['pivot_uv'] and r['anchor_uv']==pivots[i]['anchor_uv'],'source geometry '+i)
 check(r['eligible_preset_ids']==(oldmap[i]['eligible_preset_ids'] if i in oldmap else []),'motion eligibility');check(r['approval_status']=='Pending' and r['alignment_review']=='NOT_RUN','approval')
check(len(presets)==10,'preset count');checks.append('14 records / STEP 3 geometry / STEP 4 eligibility')
allids=[i for g in groups.values() for i in g['asset_ids']];check(len(allids)==14 and set(allids)==set(assets),'group partition')
for g in groups.values():check(math.isclose(g['max_visible_aspect_ratio'],max(assets[i]['visible_size_px'][0]/assets[i]['visible_size_px'][1] for i in g['asset_ids'])),'group aspect')
check(len(trans)==92 and sum('in_scene_static_cut' in r['allowed_contexts'] for r in trans.values())==50,'transition counts')
for (a,b),r in trans.items():check(a!=b and assets[a]['representation']==assets[b]['representation'] and r['duration_frames']==0 and r['transition_type']=='hard_cut' and ('in_scene_static_cut' in r['allowed_contexts'])==(assets[a]['alignment_group']==assets[b]['alignment_group'] and assets[a]['alignment_group'] in ('standing','expression_closeup')),'transition rule')
checks.append('92 directed transition candidates')
count=0
for canvas in [(960,540),(1280,720),(1920,1080)]:
 for slot in [[.08,.25,.40,.65],[.1,.1,.25,.8],[.25,.2,.5,.4]]:
  for group in groups.values():
   fits=[]
   for i in group['asset_ids']:
    r=assets[i]
    for mode in ['step02_centered_contain','common_visible_height']:
     f=m.fit(r,group,slot,mode,canvas);x,y,w,h=f['fitted_rect_px'];X,Y,W,H=[slot[j]*canvas[j%2] for j in range(4)];check(x>=X-1e-7 and y>=Y-1e-7 and x+w<=X+W+1e-7 and y+h<=Y+H+1e-7 and math.isclose(w/h,r['visible_size_px'][0]/r['visible_size_px'][1]),'fit');check(f['upscale_warning']==(h>r['visible_size_px'][1]),'scale warning');count+=1
     if mode=='common_visible_height':fits.append(f)
   check(all(math.isclose(f['fitted_rect_px'][3],fits[0]['fitted_rect_px'][3]) and all(math.isclose(x,y) for x,y in zip(f['pivot_px'],fits[0]['pivot_px'])) for f in fits),'shared geometric pivot')
checks.append('contain-fit and shared anchor geometry')
m.validate(plan,lib);check(len(plan['states'])==6 and plan['total_frames']==1350,'pilot');check(plan['protected_pause_frames']==original['protected_pause_frames'],'pause')
for s,o in zip(plan['states'],original['scenes']):
 for k in ['scene_id','asset_id','start_frame','end_frame_exclusive','motion_clips','narration_audio_id','narration_window_frames','audio_enabled','actual_audio']:check(s[k]==o[k],'pilot '+k)
for f in range(1350):
 a=m.sample(plan,f,lib);check(a['asset_id']==next(s['asset_id'] for s in original['scenes'] if s['start_frame']<=f<s['end_frame_exclusive']),'frame lookup');check(a['rendered'] is False and a['audio_enabled'] is False,'render/audio')
 if 1050<=f<1200:check(a['motion_id'] is None and a['transform']=={'translate_xy':[0,0],'scale':1,'rotation_deg':0,'opacity':1},'pause state')
checks.append('1350 frame state samples / 150 protected frames')
q=copy.deepcopy(plan);s=copy.deepcopy(q['states'][3]);s['state_id']='STATE-004B';s['start_frame']=810;s['asset_id']='CHAR-001-POSE-001';s['transition_in']='in_scene_static_cut';s['motion_clips']=[];q['states'][3]['end_frame_exclusive']=810;q['states'].insert(4,s);m.validate(q,lib);check(m.sample(q,810,lib)['asset_id']==s['asset_id'],'positive static cut')
q2=copy.deepcopy(plan);q2['states'][2]['asset_id']='CHAR-001-EXP-001';m.validate(q2,lib);check(m.sample(q2,360,lib)['representation']=='standalone_closeup','positive separate shot');checks.append('two positive transition examples')
negative=[]
def bad(name,mutator,src=plan):
 qq=copy.deepcopy(src);mutator(qq)
 try:m.validate(qq,lib)
 except (ValueError,KeyError,TypeError):negative.append(name);return
 raise ValueError('invalid plan accepted '+name)
bad('gap',lambda q:q['states'][1].update(start_frame=151));bad('unknown asset',lambda q:q['states'][0].update(asset_id='UNKNOWN'));bad('pause switch',lambda q:q['states'][5].update(start_frame=1100) or q['states'][4].update(end_frame_exclusive=1100));bad('expression with fullbody motion',lambda q:q['states'][0].update(asset_id='CHAR-001-EXP-001'));bad('ineligible motion',lambda q:q['states'][0]['motion_clips'][0].update(motion_id='MOT-CHAR-CELEBRATE-001'));bad('cross representation without reframe',lambda q:q['states'][2].update(asset_id='CHAR-001-EXP-001',explicit_reframe=False));bad('in-scene group change',lambda q:q['states'][4].update(asset_id='CHAR-001-POSE-005'),q);bad('invalid slot',lambda q:q['states'][0].update(slot_xywh=[.9,.2,.5,.5]));bad('audio enabled',lambda q:q['states'][0].update(audio_enabled=True));bad('nonidentity terminal clip',lambda q:q['states'][0].update(motion_clips=[{'start_frame':0,'end_frame_exclusive':45,'motion_id':'MOT-CHAR-ENTER-001','version':'1.0'}]))
try:m.sample(plan,1350,lib)
except ValueError:negative.append('exclusive end')
else:raise ValueError('exclusive end accepted')
checks.append('negative cases rejected')
print(json.dumps({'status':'PASS','checks':checks,'geometry_samples':count,'frame_state_samples':1350,'protected_frames':150,'positive_transition_examples':2,'negative_cases_rejected':negative,'rendered':False,'release_gate':'BLOCKED'},indent=2))
