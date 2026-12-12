#!/usr/bin/env python3
"""STEP 9 regression test, no writes, no rendering, no network."""
import argparse,copy,importlib.util,json,sys
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parent;D=ROOT/'07-motion-timeline'
s=importlib.util.spec_from_file_location('timeline09',D/'timeline-evaluator.py');tl=importlib.util.module_from_spec(s);s.loader.exec_module(tl)
parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--storyboard',type=Path);args=parser.parse_args()
checks=[];negative=[]
def ok(name,condition):
    if not condition:raise AssertionError(name)
    checks.append(name)
def reject(name,fn):
    try:fn()
    except ValueError:negative.append(name);return
    raise AssertionError('not rejected: '+name)
def close(a,b):return len(a)==len(b) and all(abs(x-y)<1e-9 for x,y in zip(a,b))
ctx=tl.context();lib=ctx['lib'];ps,mods=lib;p=tl.validate_plan(tl.read(D/'TEST-006-unified-motion-plan.json'),ctx)
ok('126 source hashes (123 previous animation files + 3 master documents)',tl.verify_snapshot()==126)
v=tl.read(REPO/'10-asset-index/master-asset-index.json')['assets'];ok('282 unique original PNG hashes',len(v)==len({r['id'] for r in v})==282 and all(tl.sha(REPO/r['repository_path'])==r['sha256'] for r in v))
a=tl.read(REPO/'05-audio/audio-asset-index.json')['records'];ok('404 unique planned audio records, no actual files',len(a)==len({r['audio_id'] for r in a})==404 and all(r['status']=='Planned' and r['files']==[] for r in a))
ok('36 indexed presets',len(ps)==36)
if args.storyboard:
    sb=tl.read(args.storyboard);ok('original storyboard checksum/timeline',tl.sha(args.storyboard)==p['storyboard_source']['sha256'] and all([round(s['start_seconds']*30),round(s['end_seconds']*30)]==[t['start_frame'],t['end_frame_exclusive']] for s,t in zip(sb['scenes'],p['scenes'])) and len(sb['scenes'])==6)
fixed=group=0
for mid,(r,pr) in ps.items():
    n=pr['duration_frames'];scope=pr['scope']
    if scope=='ordered_group_visibility':
        for count in range(2,7):
            ids=[f'T-{i}' for i in range(count)]
            for f in range(count*30+1):
                val=tl.kf.resolve(lib,mid,f,ordered_track_ids=ids)['value'];assert val=={k:int(f>=i*30) for i,k in enumerate(ids)};group+=1
    else:
        kw={'focus_target':[.60,.32,.78,.68],'required_envelope':[[.22,.26,.38,.72]]} if scope=='resolved_focus' else {}
        for f in range(n+1):
            result=tl.kf.resolve(lib,mid,f,**kw);assert result['motion_id']==mid and result['rendered'] is False
            if r['category'] in ('character','object'):assert result['value']==mods['character'].sample(pr,f)
            elif r['category']=='camera':assert mods['camera'].camera(result['value'])==result['value']
            else:assert result['value']==mods['transition'].sample(pr,f)
            fixed+=1
        if pr['playback']=='loop':assert tl.kf.resolve(lib,mid,n,**kw)['value']==tl.kf.resolve(lib,mid,0,**kw)['value']
        else:assert tl.kf.resolve(lib,mid,n,**kw)['value']==tl.kf.resolve(lib,mid,n+12,**kw)['value']
ok('all 36 preset dispatch, endpoint and group cases',True)
ok('fixed unified plan inventory',p['counts']==dict(scenes=6,tracks=33,motion_clips=7,instant_boundaries=5,audio_cues=9))
oldctx=ctx['transition_context'];oldplan=ctx['transition_plan'];oldlib=mods['transition'].library();oldcam,oldcp,oldcctx,oldcplan=oldctx;cs,ob,cl,op,oa,cp,obj=oldcctx
pause=fore=screen=cuts=fade=0;states={};minmargin=1
for f in range(1350):
    v=tl.sample_validated(p,ctx,f);old=mods['transition'].sample_pilot(oldplan,oldlib,oldctx,f);base=old['base'];ch=cs.sample(cp,f,cl);objects=ob.sample_validated(obj,op,oa,f)['tracks'];expected={x['asset_id']:x for x in base['world']};states[f]=v
    assert v['frame']==f and v['scene_id']==old['scene_id'] and v['camera']==base['camera'] and v['transition']==old['effect'] and v['source_frames']==old['source_frames'] and v['boundary']==old['boundary']
    assert v['audio_enabled'] is False and v['rendered'] is False and v['release_gate']=='BLOCKED'
    for w in v['world']:
        if w['z']==0:assert close(w['projected_bounds'],base['background_projected']);continue
        ex=expected[w['asset_id']];assert close(w['world_bounds_ltrb'],ex['bounds']) and close(w['projected_bounds'],ex['projected_bounds']) and w['transform']['opacity']==ex['opacity'];fore+=1
        ex_tr=ch['transform'] if w['z']==30 else next(x['transform'] for x in objects if x['track_id']==w['track_id']);assert w['transform']==ex_tr
        l,t,r,b=w['projected_bounds'];minmargin=min(minmargin,l,t,1-r,1-b)
    assert [{k:x[k] for k in ('slot_id','text','z','box_ltrb','projected_bounds')} for x in v['screen']]==base['screen'];screen+=len(v['screen'])
    if v['protected_pause']:
        assert 1050<=f<1200 and not v['planned_audio_cue_ids'] and not v['active_or_held_clips'] and all(w['transform']==tl.IDENTITY for w in v['world']) and {w['asset_id'] for w in v['world'] if w['z']==20}=={'GFX-FRUIT-APPLE'};pause+=1
    cuts+=v['boundary'] is not None;fade+=v['transition']['mode']=='fade_out'
ok('1350-frame independent evaluation parity with STEP 8 including transforms',len(states)==1350 and fore==3000 and screen==1350)
ok('protected pause, boundaries and fade counts',pause==150 and cuts==5 and fade==15)
def opacity(f,aid):return next(x['transform']['opacity'] for x in states[f]['world'] if x['asset_id']==aid)
ok('reveal boundaries and final cream',opacity(689,'GFX-FRUIT-APPLE')==0 and opacity(690,'GFX-FRUIT-APPLE')==1 and states[1349]['transition']['weights']=={'A':0.,'color':1.})
ok('camera starts/holds/resets',states[239]['camera']['zoom']==1 and states[270]['camera']['zoom']==1.03 and states[300]['camera']['zoom']==1.06 and states[359]['camera']['zoom']==1.06 and states[360]['camera']['zoom']==1)
ok('deterministic seeking',all(tl.sample_validated(p,ctx,f)==states[f] for f in [1349,0,1200,690,689,300,270,1050,1199,150,960,660]))
# Mutations of separate copies; nothing in the repository changes.
def bad(name,fn):
    q=copy.deepcopy(p);fn(q);reject(name,lambda:tl.validate_plan(q,ctx))
def track(q,scene,kind):return next(t for t in q['scenes'][scene]['tracks'] if t['kind']==kind)
def clip(q,scene,kind):return track(q,scene,kind)['clips'][0]
bad('duration extension',lambda q:q.update(duration_extension_frames=1))
bad('scene gap',lambda q:q['scenes'][1].update(start_frame=151))
bad('scene overlap',lambda q:q['scenes'][1].update(start_frame=149))
bad('duplicate track ID',lambda q:track(q,1,'character').update(track_id=track(q,0,'character')['track_id']))
bad('duplicate clip ID',lambda q:clip(q,1,'character').update(clip_id=clip(q,0,'character')['clip_id']))
bad('unknown preset',lambda q:clip(q,0,'character').update(motion_id='MOT-CHAR-UNKNOWN-999'))
bad('wrong preset version',lambda q:clip(q,0,'character').update(version='9.0'))
bad('category mismatch',lambda q:clip(q,0,'character').update(motion_id='MOT-CAM-ZOOM-001'))
bad('overlapping clip',lambda q:track(q,0,'character')['clips'].append(dict(clip(q,0,'character'),clip_id='OTHER',start_frame=30)))
bad('out of scene clip',lambda q:clip(q,0,'character').update(end_frame_exclusive=180))
bad('wrong duration',lambda q:clip(q,1,'camera').update(end_frame_exclusive=299))
bad('reveal duplicate member',lambda q:track(q,3,'reveal')['ordered_track_ids'].append(track(q,3,'reveal')['ordered_track_ids'][0]))
bad('motion during protected scene',lambda q:track(q,4,'character')['clips'].append(dict(clip(q,0,'character'),clip_id='PAUSE',start_frame=1050,end_frame_exclusive=1110)))
bad('early cut',lambda q:q['boundaries'][-1].update(frame=1199))
bad('audio activated',lambda q:q['audio_cues'][0]['cue'].update(enabled=True))
bad('audio cue within pause',lambda q:q['audio_cues'][4].update(start_frame=1050,end_frame_exclusive=1080))
bad('wrong terminal policy',lambda q:clip(q,1,'camera').update(terminal_policy='identity_after'))
bad('unapproved title edit',lambda q:track(q,0,'screen').update(text='Edited title'))
bad('unapproved slot edit',lambda q:track(q,0,'character').update(slot_xywh=[.1,.2,.3,.4]))
bad('unapproved source hash edit',lambda q:q['source_sha256'].update({'fake':'0'*64}))
reject('frame 1350 invalid',lambda:tl.sample_validated(p,ctx,1350));reject('negative frame invalid',lambda:tl.sample_validated(p,ctx,-1));reject('fractional project frame invalid',lambda:tl.sample_validated(p,ctx,1.5));reject('unresolved focus',lambda:tl.kf.resolve(lib,'MOT-CAM-FOCUS-001',0));reject('reveal missing members',lambda:tl.kf.resolve(lib,'MOT-OBJ-REVEAL-001',0));reject('negative local frame',lambda:tl.kf.resolve(lib,'MOT-CHAR-IDLE-001',-1))
ok('negative cases fail closed',len(negative)==26)
print(json.dumps({'status':'PASS','checks':checks,'negative_cases_rejected':negative,'counts':{'fixed_preset_samples':fixed,'reveal_samples':group,'pilot_frames':len(states),'foreground_samples':fore,'screen_samples':screen,'protected_frames':pause,'cut_events':cuts,'fade_frames':fade,'minimum_safe_margin':minmargin},'runtime_visual':'NOT_RUN','release_gate':'BLOCKED'},indent=2))
