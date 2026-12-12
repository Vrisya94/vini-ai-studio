#!/usr/bin/env python3
"""STEP11 deterministic draft planner; no network, rendering, TTS or approvals.
Run in compatible environment with complete repository, not the delta ZIP alone.
"""
import argparse, collections, hashlib, importlib.util, json, math, re, sys
from pathlib import Path
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
ANIM=ROOT/'12-animation-system'
IDENTITY={'translate_xy':[0,0],'scale':1,'rotation_deg':0,'opacity':1}
def need(ok,msg):
    if not ok: raise ValueError(msg)
def read(p):return json.loads(Path(p).read_text(encoding='utf8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def index(rows,key):
    out={r[key]:r for r in rows};need(len(out)==len(rows),'duplicate index ID');return out
def load_library():
    snapshot=read(HERE/'template-source-snapshot.json')['source_sha256']
    for p,h in snapshot.items():need(sha(ROOT/p)==h,'source drift: '+p)
    visual=index(read(ROOT/'10-asset-index/master-asset-index.json')['assets'],'id')
    audio=index(read(ROOT/'05-audio/audio-asset-index.json')['records'],'audio_id')
    motion=index(read(ANIM/'07-motion-timeline/master-motion-index.json')['records'],'motion_id')
    assets=index(read(ANIM/'01-motion-assets/motion-asset-register.json')['records'],'asset_id')
    objects=index(read(ANIM/'04-object-motion/object-motion-eligibility-mapping.json')['records'],'asset_id')
    chars=index(read(ANIM/'02-character-motion/kaysan-motion-mapping.json')['records'],'asset_id')
    need(len(visual)==len(assets)==282 and len(audio)==404 and len(motion)==36 and len(objects)==253,'inventory counts')
    need(set(visual)==set(assets),'asset index mismatch')
    profiles={}
    for r in read(HERE/'animation-template-register.json')['records']:
        p=HERE/r['profile_path'];need(sha(p)==r['sha256'],'profile drift');d=read(p);need(d['template_id']==r['template_id'],'profile ID');profiles[r['template_id']]=d
    need(len(profiles)==8,'profile count')
    spec=importlib.util.spec_from_file_location('step11_resolver',ANIM/'07-motion-timeline/keyframe-resolver.py');kf=importlib.util.module_from_spec(spec);spec.loader.exec_module(kf)
    lib=kf.load_library()
    return dict(visual=visual,audio=audio,motion=motion,assets=assets,objects=objects,chars=chars,profiles=profiles,kf=kf,lib=lib,snapshot=snapshot)
def validate_brief(b,L):
    need(isinstance(b,dict) and set(b)=={'project_id','template_id','topic','audience_age','language','duration_seconds','output_profile','items'},'brief fields')
    need(isinstance(b['project_id'],str) and re.fullmatch(r'VINI-ANIM-[A-Z0-9-]+-v1\.0',b['project_id']),'project ID')
    need(b['template_id'] in L['profiles'],'template ID');p=L['profiles'][b['template_id']]
    need(isinstance(b['topic'],str) and 1<=len(b['topic'].strip())<=80,'topic length')
    need(b['audience_age']==[4,6] and b['language'] in p['languages'],'audience/language')
    need(type(b['duration_seconds']) is int and 6<=b['duration_seconds']<=p['max_project_seconds'],'duration')
    need(b['output_profile'] in ('lite','standard','full_hd'),'output profile')
    items=b['items'];need(isinstance(items,list) and p['min_items']<=len(items)<=p['max_items'],'item count')
    concepts=[]
    for i in items:
        need(isinstance(i,dict) and 'asset_id' in i and set(i)<= {'asset_id','text','text_en'},'item fields')
        a=i['asset_id'];need(a in L['objects'],'unknown/noneducational asset');v=L['visual'][a];need(v['collection_id'] in p['allowed_collections'],'collection')
        need(p['required_variant'] is None or v['variant']==p['required_variant'],'quiz requires unlabelled illustration')
        if p['custom_text_required']:
            required={'id-ID':['text'],'en-US':['text_en'],'bilingual':['text','text_en']}[b['language']]
            need(set(i)=={'asset_id',*required},'authored text language fields')
            for k in required:need(isinstance(i[k],str) and 1<=len(i[k].strip())<=100,'authored text length')
        else:need(set(i)=={'asset_id'},'text only for authored story/presentation')
        concepts.append((v['collection_id'],v['concept_id']))
    need(p['mode']=='story' or len(set(concepts))==len(concepts),'duplicate concept')
    n=len(items)*(2 if p['mode']=='quiz' else 1)
    need(b['duration_seconds']>=n*p['minimum_scene_seconds'],'insufficient duration for scene minimum')
    return p

def generate(b,L):
    p=validate_brief(b,L);total=b['duration_seconds']*30
    roles=[(it,kind) for it in b['items'] for kind in (['question','answer'] if p['mode']=='quiz' else [p['mode']])]
    q,r=divmod(total,len(roles));scenes=[];cues=[];requests=[];subs=[];pauses=[];bounds=[];cursor=0
    languages=['id-ID','en-US'] if b['language']=='bilingual' else [b['language']]
    src={k:L['snapshot'][k] for k in ['10-asset-index/master-asset-index.json','05-audio/audio-asset-index.json','12-animation-system/07-motion-timeline/master-motion-index.json']}
    def asset_track(sid,kind,aid,slot,z):
        v=L['visual'][aid];m=L['assets'][aid];need(v['sha256']==m['sha256'],'visual/motion mismatch');need(sha(ROOT/v['repository_path'])==v['sha256'],'selected PNG checksum')
        return {'track_id':sid+'-'+kind.upper(),'kind':kind,'asset_id':aid,'repository_path':v['repository_path'],'sha256':v['sha256'],'slot_xywh':slot,'z':z,'space':'world','fit':'contain','visible_size_px':m['visible_size_px'],'pivot_uv':[.5,1] if kind=='character' else [.5,.5]}
    for j,(item,kind) in enumerate(roles):
        sid=f'SCENE-{j+1:03d}';a=cursor;e=a+q+(j<r);cursor=e;aid=item['asset_id'];v=L['visual'][aid]
        pose='CHAR-001-POSE-008' if kind=='question' else p['character_pose']
        tracks=[asset_track(sid,'background',p['default_background'],[0,0,1,1],0),asset_track(sid,'character',pose,[.08,.26,.28,.60],30),asset_track(sid,'object',aid,[.43,.26,.46,.43],20)]
        if kind=='question': title='Apa nama gambar ini?' if b['language']!='en-US' else 'What is this?';title='Apa nama gambar ini? / What is this?' if b['language']=='bilingual' else title
        elif kind in ('story','presentation'):title='Cerita Kaysan' if kind=='story' else 'Mari belajar';title=('Kaysan’s story' if kind=='story' else 'Let’s learn') if b['language']=='en-US' else title;title=title+(' / Kaysan’s story' if kind=='story' else ' / Let’s learn') if b['language']=='bilingual' else title
        elif v['has_label']:title={'id-ID':'Mari belajar','en-US':'Let’s learn','bilingual':'Mari belajar / Let’s learn'}[b['language']]
        else:title=' / '.join(v['name_id'] if lang=='id-ID' else v['name_en'] for lang in languages)
        def screen(name,text,slot):return {'track_id':sid+'-'+name,'kind':'screen','text':text,'slot_xywh':slot,'space':'screen','z':40}
        tracks.append(screen('TITLE',title,[.08,.06,.84,.13]))
        if kind in ('story','presentation'):tracks.append(screen('BODY',' / '.join(item['text' if l=='id-ID' else 'text_en'] for l in languages),[.40,.75,.51,.15]))
        pause=[e-150,e] if kind=='question' else None
        clips=[]
        if kind!='question':
            for track,mid in [(tracks[1],p['motion_candidates']['character']),(tracks[2],p['motion_candidates']['object'])]:
                if mid is None:continue
                elig=L['chars'][track['asset_id']]['eligible_preset_ids'] if track['kind']=='character' else L['objects'][track['asset_id']]['eligible_motion_ids']
                need(mid in elig,'motion eligibility');m=L['motion'][mid];n=m['duration']['frames'];need(m['category']==track['kind'] and m['scope']=='whole_sprite','motion category')
                clips.append({'clip_id':sid+'-'+track['kind'].upper()+'-CLIP','track_id':track['track_id'],'motion_id':mid,'version':m['version'],'start_frame':a,'end_frame_exclusive':a+n,'terminal_policy':'identity_after' if track['kind']=='character' else 'hold_terminal'})
        if pause:pauses.append({'scene_id':sid,'frames':pause,'samples':[x*1600 for x in pause],'policy':'static_silent_no_answer'})
        # Pronunciation lookup by exact original visual ID and language, not string similarity.
        if kind in ('teach','answer'):
            for k,l in enumerate(languages):
                matches=[x for x in L['audio'].values() if x['category']=='pronunciation' and x['language']==l and aid in x['related_visual_assets']]
                need(len(matches)==1,'missing/ambiguous pronunciation link');ar=matches[0];s=a+30+k*90;end=s+60;need(end<=e-30,'pronunciation budget')
                cue={'cue_id':f'CUE-{len(cues)+1:03d}','scene_id':sid,'audio_id':ar['audio_id'],'version':ar['version'],'language':l,'transcript':ar['transcript'],'start_frame':s,'end_frame_exclusive':end,'start_sample':s*1600,'end_sample_exclusive':end*1600,'enabled':False,'actual_file':None,'status':'Planned budget only','rights_gate':'BLOCKED'};cues.append(cue)
                subs.append({'cue_id':cue['cue_id'],'scene_id':sid,'text':ar['transcript'],'start_frame':s,'end_frame_exclusive':end,'enabled':False,'slot':None,'status':'Draft timing only'})
        elif kind in ('story','presentation','question'):
            for k,l in enumerate(languages):
                text=item['text' if l=='id-ID' else 'text_en'] if kind!='question' else ('Apa nama gambar ini?' if l=='id-ID' else 'What is this?')
                last=pause[0] if pause else e-30;first=a+15;span=(last-first)//len(languages);s=first+k*span;end=s+span;need(end>s,'unbound narration window')
                requests.append({'request_id':f'REQ-{len(requests)+1:03d}','scene_id':sid,'language':l,'transcript':text,'audio_id':None,'start_frame':s,'end_frame_exclusive':end,'enabled':False,'status':'Unbound; review script and duration before registering audio','rights_gate':'BLOCKED'})
        sc={'scene_id':sid,'start_frame':a,'end_frame_exclusive':e,'kind':kind,'tracks':tracks,'motion_clips':clips,'camera':{'center_xy':[.5,.5],'zoom':1,'motion_id':'MOT-CAM-STATIC-001'},'protected_pause_frames':pause}
        if j:bounds.append({'frame':a,'from_scene_id':scenes[-1]['scene_id'],'to_scene_id':sid,'motion_id':'MOT-TRANS-CUT-001','duration_frames':0})
        scenes.append(sc)
    return {'document_id':'VINI-MOT-PRODUCTION-DRAFT-001','version':'1.0','status':'Plan Only','brief':b,'fps':30,'canvas_px':[1920,1080],'output_size_px':{'lite':[960,540],'standard':[1280,720],'full_hd':[1920,1080]}[b['output_profile']],'total_frames':total,'sample_rate':48000,'scenes':scenes,'boundaries':bounds,'audio_cues':cues,'narration_requests':requests,'subtitle_drafts':subs,'protected_pauses':pauses,'source_sha256':src,'audio_enabled':False,'subtitle_enabled':False,'cloud_enabled':False,'actual_outputs':[],'release_gate':'BLOCKED','engine_compatibility':'STEP11_DRAFT_NOT_STEP9_PILOT_SCHEMA','counts':{'scenes':len(scenes),'tracks':sum(len(s['tracks']) for s in scenes),'motion_clips':sum(len(s['motion_clips']) for s in scenes),'audio_cues':len(cues),'unbound_narration_requests':len(requests),'subtitle_drafts':len(subs),'protected_pauses':len(pauses),'boundaries':len(bounds)}}

def geometry_qc(plan,L):
    # Conservative AABB check at every frame with original evaluator and fixed camera.
    ref=L['lib'][1]['character'];samples=0;min_margin=1
    def box(slot):x,y,w,h=slot;return [x,y,x+w,y+h]
    def overlap(a,b):return max(a[0],b[0])<min(a[2],b[2])-1e-9 and max(a[1],b[1])<min(a[3],b[3])-1e-9
    for sc in plan['scenes']:
        for f in range(sc['start_frame'],sc['end_frame_exclusive']):
            occupied=[]
            for t in sc['tracks']:
                if t['kind']=='background':continue
                if t['kind']=='screen':b=box(t['slot_xywh'])
                else:
                    c=next((c for c in sc['motion_clips'] if c['track_id']==t['track_id']),None);tr=IDENTITY
                    if c and c['start_frame']<=f<c['end_frame_exclusive']:tr=L['kf'].resolve(L['lib'],c['motion_id'],f-c['start_frame'])['value']
                    b=ref.transformed_bounds(t['slot_xywh'],t['visible_size_px'],t['pivot_uv'],tr)
                margin=min(b[0],b[1],1-b[2],1-b[3]);need(margin>=.05-1e-9,'safe area violation');min_margin=min(margin,min_margin)
                need(not any(overlap(b,old) for old in occupied),'foreground/screen slot overlap');occupied.append(b);samples+=1
    return {'geometry_samples':samples,'minimum_safe_margin':min_margin,'rendered':False}
def validate(plan,L):
    need(plan==generate(plan['brief'],L),'plan differs from deterministic compiler; review and regenerate')
    return geometry_qc(plan,L)
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('brief',type=Path);ap.add_argument('--output',type=Path);ap.add_argument('--validate-plan',action='store_true');a=ap.parse_args();L=load_library();b=read(a.brief);p=b if a.validate_plan else generate(b,L);qc=validate(p,L);print(json.dumps(qc),file=sys.stderr);s=json.dumps(p,ensure_ascii=False,indent=2)+'\n'
    if a.output:
        # Never overwrite a file (including prior plans or master assets).
        with a.output.open('x',encoding='utf8') as f:f.write(s)
    else:print(s,end='')
