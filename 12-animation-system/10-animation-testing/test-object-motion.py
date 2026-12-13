#!/usr/bin/env python3
"""Reproducible STEP 6 numerical tests, no installation or rendering."""
import argparse, collections, copy, hashlib, importlib.util, json, math
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--storyboard',type=Path);args=p.parse_args();root=args.root.resolve();base=root/'12-animation-system';o=base/'04-object-motion'
def load(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
spec=importlib.util.spec_from_file_location('obj',o/'sample-object-motion.py');s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
ref=s.ref; presets,assets=s.library();reg=load(o/'object-motion-register.json');mp=load(o/'object-motion-eligibility-mapping.json');plan=load(o/'TEST-006-object-motion-plan.json');old=load(base/'03-expression-system/TEST-006-character-state-plan.json')
vis=load(root/'10-asset-index/master-asset-index.json')['assets'];assert len(vis)==len({v['id'] for v in vis})==282
for v in vis:assert sha(root/v['repository_path'])==v['sha256']
assert len({v['audio_id'] for v in load(root/'05-audio/audio-asset-index.json')['records']})==404
for d in (reg,mp,plan):
 for path,h in d['source_sha256'].items():assert sha(root/path)==h
assert len(assets)==253 and collections.Counter(v['motion_class'] for v in assets.values())=={'object_illustration':91,'bilingual_composite':115,'educational_symbol':47}
mr={r['asset_id']:r for r in load(base/'01-motion-assets/motion-asset-register.json')['records']};el={r['asset_id']:r for r in load(base/'01-motion-assets/motion-eligibility.json')['records']};ab={r['asset_id']:r for r in load(base/'01-motion-assets/alpha-bounds-index.json')['records']};pv={r['asset_id']:r for r in load(base/'01-motion-assets/anchor-pivot-mapping.json')['records']}
assert set(assets)=={i for i,r in mr.items() if r['motion_class'] in ('object_illustration','bilingual_composite','educational_symbol')}
assert len(presets)==len(reg['records'])==10
for r in reg['records']:
 assert sha(base/r['preset_path'])==r['sha256'];v=presets[r['motion_id']];assert r['eligible_count']==len(v['eligible_asset_ids']) and v['approval_status']=='Pending'
for i,r in assets.items():
 assert r['source_sha256']==mr[i]['sha256'] and r['repository_path']==mr[i]['repository_path'] and r['source_size_px']==mr[i]['source_size_px'] and r['visible_size_px']==mr[i]['visible_size_px'] and r['alpha_nonzero_bbox_ltrb']==ab[i]['alpha_nonzero_bbox_ltrb'] and r['pivot_uv']==pv[i]['pivot_uv']
 c=r['motion_class'];ids=[mid for mid,v in presets.items() if i in v['eligible_asset_ids']];assert set(ids)==set(r['eligible_motion_ids']) and len(ids)==(10 if c=='object_illustration' else 6)
 for mid in ids:assert set(presets[mid]['required_operations_by_class'][c])<=set(el[i]['candidate_operations']+el[i]['requires_visual_review'])
 if c!='object_illustration':assert not set(ids)&{'MOT-OBJ-'+n for n in ('POP-001','FLOAT-001','BOUNCE-001','ROTATE-001')}
frames=geometry=0
for mid,v in presets.items():
 if v['scope']!='whole_sprite':continue
 ref.validate(v);n=v['duration_frames'];assert ref.sample(v,n)==ref.state(v['keyframes'][-1]) and ref.sample(v,n+15)==(ref.sample(v,15) if v['playback']=='loop' else ref.state(v['keyframes'][-1]))
 for f in range(n+1):
  tr=ref.sample(v,f);frames+=1
  assert 0<=tr['opacity']<=1 and tr['scale']>0
  for i in v['eligible_asset_ids']:
   r=assets[i];bb=ref.transformed_bounds([.45,.25,.42,.55],r['visible_size_px'],r['pivot_uv'],tr)
   assert min(bb[:2])>=.05-1e-9 and max(bb[2:])<=.95+1e-9,(mid,i,f,bb)
   geometry+=1
reveal_samples=0;rp=presets['MOT-OBJ-REVEAL-001']
for n in range(2,7):
 ids=[str(i) for i in range(n)];g={'ordered_track_ids':ids,'start_frame':3,'end_frame_exclusive':3+n*30,'step_frames':30}
 for f in range(3+n*30+2):
  assert s.reveal(g,rp,f)=={i:int(f>=3+j*30) for j,i in enumerate(ids)};reveal_samples+=1
s.validate_plan(plan,presets,assets);assert plan['protected_pause_frames']==old['protected_pause_frames']==[1050,1200] and len(plan['scenes'])==6
for sc,st in zip(plan['scenes'],old['states']):
 for k in ('scene_id','start_frame','end_frame_exclusive','narration_audio_id','narration_window_frames'):assert sc[k]==st[k]
assert sum(len(sc['tracks']) for sc in plan['scenes'])==7 and len({t['asset_id'] for sc in plan['scenes'] for t in sc['tracks']})==3
projection='NOT_RUN'
if args.storyboard:
 assert sha(args.storyboard)==plan['storyboard_source']['sha256'];sb=load(args.storyboard)
 for sc,orig in zip(plan['scenes'],sb['scenes']):
  assert sc['scene_id']==orig['scene_id'];layers=[l for l in orig['layers'] if l['z']==20];assert len(layers)==len(sc['tracks'])
  for t,l in zip(sc['tracks'],layers):assert [t[k] for k in ('source_slot_id','asset_id','repository_path','source_sha256','slot_xywh','z','fit')]==[l[k] for k in ('slot_id','asset_id','repository_path','sha256','box','z','fit')]
 projection='PASS'
pilot_samples=protected=track_samples=0
for f in range(1350):
 result=s.sample_validated(plan,presets,assets,f);pilot_samples+=1
 for t in result['tracks']:
  track_samples+=1;bb=t['bounds_ltrb'];assert min(bb[:2])>=.05-1e-9 and max(bb[2:])<=.95+1e-9,(f,t)
 if 1050<=f<1200:
  assert len(result['tracks'])==1 and result['tracks'][0]['asset_id']=='GFX-FRUIT-APPLE' and result['tracks'][0]['transform']==s.IDENTITY and not result['audio_enabled'];protected+=1
 if 660<=f<690:assert [t['transform']['opacity'] for t in result['tracks']]==[1,0]
 if 690<=f<960:assert [t['transform']['opacity'] for t in result['tracks']]==[1,1]
# targeted negative configurations
bad=[]
def reject(name,mut):
 q=copy.deepcopy(plan);mut(q)
 try:s.validate_plan(q,presets,assets)
 except (ValueError,KeyError,TypeError):bad.append(name)
 else:raise AssertionError(name)
reject('unknown asset',lambda q:q['scenes'][0]['tracks'][0].update(asset_id='UNKNOWN'))
reject('bad hash',lambda q:q['scenes'][0]['tracks'][0].update(source_sha256='0'*64))
reject('timeline gap',lambda q:q['scenes'][1].update(start_frame=151))
reject('unsafe slot',lambda q:q['scenes'][0]['tracks'][0].update(slot_xywh=[0,0,.2,.2]))
reject('bad clip duration',lambda q:q['scenes'][1]['tracks'][0]['motion_clip'].update(end_frame_exclusive=209))
reject('rotation on symbol',lambda q:q['scenes'][5]['tracks'][0].update(motion_clip={'motion_id':'MOT-OBJ-ROTATE-001','start_frame':1200,'end_frame_exclusive':1260}))
reject('motion during pause',lambda q:q['scenes'][4]['tracks'][0].update(motion_clip={'motion_id':'MOT-OBJ-PULSE-001','start_frame':1050,'end_frame_exclusive':1080}))
reject('duplicate reveal member',lambda q:q['scenes'][3]['reveal_groups'][0]['ordered_track_ids'].__setitem__(1,q['scenes'][3]['reveal_groups'][0]['ordered_track_ids'][0]))
reject('reveal group bad duration',lambda q:q['scenes'][3]['reveal_groups'][0].update(end_frame_exclusive=719))
reject('group and single clip',lambda q:q['scenes'][3]['tracks'][0].update(motion_clip={'motion_id':'MOT-OBJ-PULSE-001','start_frame':660,'end_frame_exclusive':690}))
reject('group slots overlap',lambda q:q['scenes'][3]['tracks'][1].update(slot_xywh=q['scenes'][3]['tracks'][0]['slot_xywh']))
reject('audio enabled',lambda q:q.update(audio_enabled=True))
try:s.sample_validated(plan,presets,assets,1350)
except ValueError:bad.append('exclusive terminal project frame')
else:raise AssertionError('terminal frame accepted')
print(json.dumps({'status':'PASS','original_png_checksums':282,'audio_ids':404,'mapped_assets':253,'presets':10,'asset_preset_pairs':sum(len(r['eligible_motion_ids']) for r in assets.values()),'keyframe_samples':frames,'geometry_samples':geometry,'reveal_samples':reveal_samples,'pilot_frames':pilot_samples,'pilot_track_samples':track_samples,'protected_frames':protected,'invalid_cases_rejected':bad,'source_projection':projection,'actual_render':False},indent=2))
