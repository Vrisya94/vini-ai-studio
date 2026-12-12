#!/usr/bin/env python3
"""Fixed pilot wrapper around STEP 9. No media playback, mix, synthesis or rendering."""
import argparse,json,hashlib,importlib.util,sys
from pathlib import Path
sys.dont_write_bytecode=True
DIR=Path(__file__).resolve().parent; ROOT=DIR.parent; REPO=ROOT.parent
PLAN_SHA='c6a3a01f5068de4bca45a7477ddb008df5aebc78d88f6e7da60ed22242e69f99';SNAP_SHA='a64708801a327a10ef4341d4d8ccb39202ef8012e09e46512c5101b5af07b9d1'
def need(ok,msg):
    if not ok:raise ValueError(msg)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def load(name,p):
    s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def verified(base,rel,h):
    p=(base/rel).resolve();need(p.is_relative_to(base.resolve()) and p.is_file() and sha(p)==h,'source or component mismatch: '+rel);return p
def validate_schedule(cues,subs,visual):
    need(len(cues)==9 and len(subs)==6,'cue/subtitle count');seen=set();windows=[]
    for c,src in zip(cues,visual['audio_cues']):
        need(all(c[k]==src[k] for k in ('cue_id','start_frame','end_frame_exclusive','cue')),'cue differs from STEP 9')
        a,b=c['start_frame'],c['end_frame_exclusive'];x,y=c['start_sample'],c['end_sample_exclusive']
        need(type(x) is int and type(y) is int and x==a*1600 and y==b*1600 and c['budget_samples']==y-x and 0<=x<y<=2160000,'sample clock')
        need(not (x<1920000 and 1680000<y),'protected silence intrusion');need(c['cue_id'] not in seen and c['enabled'] is False and c['cue']['enabled'] is False and c['actual_samples'] is None and c['actual_sha256'] is None and c['release_gate']=='BLOCKED','cue state');seen.add(c['cue_id']);windows.append((x,y))
    windows.sort();need(all(a[1]<=b[0] for a,b in zip(windows,windows[1:])),'cue overlap')
    nar=[c for c in cues if c['cue']['category']=='narration'];need(len(nar)==6,'narration count')
    for s,c in zip(subs,nar):
        need(s['cue_id']==c['cue_id'] and s['audio_id']==c['cue']['audio_id'] and s['scene_id']==c['cue']['scene_id'] and s['text']==c['cue']['transcript'] and s['start_frame']==c['start_frame'] and s['end_frame_exclusive']==c['end_frame_exclusive'] and s['enabled'] is False and s['actual_start_sample'] is None and s['actual_end_sample_exclusive'] is None,'subtitle drift or activation')
def context():
    plan=read(verified(DIR,'TEST-006-synchronized-production-plan.json',PLAN_SHA));snap=read(verified(DIR,'audio-sync-source-snapshot.json',SNAP_SHA));need(snap['previous_animation_file_count']==135 and len(snap['source_sha256'])==144,'snapshot coverage')
    for rel,h in snap['source_sha256'].items():verified(REPO,rel,h)
    for rel,h in plan['component_sha256'].items():verified(ROOT,rel,h)
    need(plan['release_gate']=='BLOCKED' and plan['rights_preflight']=='BLOCKED' and plan['actual_outputs']==[] and all(plan[k] is False for k in ('audio_enabled','optional_sfx_enabled','music_enabled','subtitle_enabled')),'activation prohibited')
    v=load('timeline09',DIR/'timeline-evaluator.py');vc=v.context();vp=v.validate_plan(read(verified(REPO,plan['visual_plan_reference'],plan['visual_plan_sha256'])),vc)
    cues=read(DIR/'audio-cue-timeline.json')['cues'];subs=read(DIR/'subtitle-timing-system.json')['records'];validate_schedule(cues,subs,vp)
    ai=read(REPO/'05-audio/audio-asset-index.json');audio={r['audio_id']:r for r in ai['records']};mi=read(DIR/'master-motion-index.json');motion={r['motion_id']:r for r in mi['records']};reg=read(DIR/'audio-motion-sync-register.json')
    need(len(audio)==404 and len(motion)==36 and len(reg['audio_records'])==404 and len(reg['motion_records'])==36 and {r['audio_id'] for r in reg['audio_records']}==set(audio) and {r['motion_id'] for r in reg['motion_records']}==set(motion),'index coverage')
    need(all(r['status']=='Planned' and r['license_status']=='Pending' and r['files']==[] for r in audio.values()) and not read(REPO/'05-audio/audio-rights-register.json')['records'],'requires versioned source review')
    for c in cues:
        r=audio[c['cue']['audio_id']];need(all(c['cue'][k]==r[k] for k in ('version','category','language','voice_id','planned_master_path','transcript')),'cue master mismatch')
    return dict(plan=plan,cues=cues,subs=subs,audio=audio,motion=motion,visual=vp,visual_ctx=vc,visual_evaluator=v)
def sample(ctx,f):
    out=ctx['visual_evaluator'].sample_validated(ctx['visual'],ctx['visual_ctx'],f);a=f*1600;b=a+1600
    scheduled=[c['cue_id'] for c in ctx['cues'] if c['start_sample']<=a<c['end_sample_exclusive']];drafts=[s['subtitle_id'] for s in ctx['subs'] if s['start_frame']<=f<s['end_frame_exclusive']]
    need(scheduled==out['planned_audio_cue_ids'],'STEP9 cue parity');need(not out['protected_pause'] or not (scheduled or drafts),'protected pause')
    return dict(visual=out,sample_interval=[a,b],planned_audio_cue_ids=scheduled,draft_subtitle_ids=drafts,actual_audio_enabled=False,subtitle_enabled=False,actual_audio_mixed=False,actual_silence_verified=False,release_gate='BLOCKED')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('frame',type=int);a=p.parse_args();print(json.dumps(sample(context(),a.frame),ensure_ascii=False,indent=2))
