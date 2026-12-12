#!/usr/bin/env python3
"""Fixed TEST-006 timeline compiler/validator and deterministic frame evaluator. Standard library only."""
import argparse,copy,json,math,sys,importlib.util
from pathlib import Path
sys.dont_write_bytecode=True
DIR=Path(__file__).resolve().parent;ROOT=DIR.parent;REPO=ROOT.parent
s=importlib.util.spec_from_file_location('keyframe09',DIR/'keyframe-resolver.py');kf=importlib.util.module_from_spec(s);s.loader.exec_module(kf)
read,sha,need=kf.read,kf.sha,kf.need
IDENTITY={'translate_xy':[0,0],'scale':1,'rotation_deg':0,'opacity':1}
CAMERA={'center_xy':[.5,.5],'zoom':1}
SOURCE_PLANS=['02-character-motion/TEST-006-character-motion-plan.json','03-expression-system/TEST-006-character-state-plan.json','04-object-motion/TEST-006-object-motion-plan.json','05-camera-motion/TEST-006-camera-motion-plan.json','06-transitions/TEST-006-transition-plan.json']
def overlap(a,b,c,d):return a<d and c<b
def isint(x):return type(x) is int

def verify_snapshot():
    snap=read(DIR/'source-snapshot.json');entries=snap['source_sha256'];need(snap['previous_animation_file_count']==123 and sum(k.startswith('12-animation-system/') for k in entries)==123 and len(entries)==126,'snapshot coverage')
    for rel,h in entries.items():
        path=REPO/rel;need(path.resolve().is_relative_to(REPO.resolve()) and path.is_file() and sha(path)==h,'source snapshot mismatch: '+rel)
    return len(entries)

def context():
    verify_snapshot()
    lib=kf.load_library();ps,mods=lib;tr=mods['transition'];tc=tr.context();tp=tr.validate_plan(read(ROOT/SOURCE_PLANS[-1]),tr.library(),tc)
    cam,cp,cctx,cplan=tc;cs,ob,cl,op,oa,cstate,obj=cctx
    char=read(ROOT/SOURCE_PLANS[0]);need(len(char['scenes'])==6,'character source scenes')
    for a,b in zip(char['scenes'],cstate['states']):
        need(all(a[k]==b[k] for k in ('scene_id','asset_id','start_frame','end_frame_exclusive','motion_clips','narration_audio_id','narration_window_frames')),'STEP4/5 drift')
    assets={a['asset_id']:a for a in read(ROOT/'01-motion-assets/motion-asset-register.json')['records']};bounds={a['asset_id']:a for a in read(ROOT/'01-motion-assets/alpha-bounds-index.json')['records']};pivots={a['asset_id']:a for a in read(ROOT/'01-motion-assets/anchor-pivot-mapping.json')['records']}
    return {'lib':lib,'transition_context':tc,'transition_plan':tp,'character_plan':cstate,'object_plan':obj,'camera_plan':cplan,'assets':assets,'bounds':bounds,'pivots':pivots}

def compile_plan(ctx):
    scenes=[];tp=ctx['transition_plan'];lib=ctx['lib'];ps=lib[0];clipn=0
    def clip(c,behavior):
        nonlocal clipn
        clipn+=1
        return {'clip_id':f'MOTION-CLIP-{clipn:03d}','motion_id':c['motion_id'],'version':ps[c['motion_id']][0]['version'],'start_frame':c['start_frame'],'end_frame_exclusive':c['end_frame_exclusive'],'terminal_policy':behavior}
    for c,o,cam in zip(ctx['character_plan']['states'],ctx['object_plan']['scenes'],ctx['camera_plan']['scenes']):
        sid=c['scene_id'];a,b=c['start_frame'],c['end_frame_exclusive'];tracks=[]
        def track(tid,kind,z,**kwargs):
            tracks.append({'track_id':tid,'kind':kind,'z':z,'start_frame':a,'end_frame_exclusive':b,**kwargs})
        track(sid+'-BACKGROUND','background',0,asset_id=cam['background_asset_id'],box_ltrb=cam['background_box_ltrb'],clips=[])
        for t in o['tracks']:
            cc=t['motion_clip'];track(t['track_id'],'object',20,asset_id=t['asset_id'],slot_xywh=t['slot_xywh'],fit=t['fit'],clips=[clip(cc,'hold_terminal')] if cc else [])
        track(sid+'-CHARACTER','character',30,asset_id=c['asset_id'],state_id=c['state_id'],alignment_mode=c['alignment_mode'],slot_xywh=c['slot_xywh'],clips=[clip(x,'identity_after') for x in c['motion_clips']])
        for i,screen in enumerate(cam['screen_layers']):track(sid+f'-SCREEN-{i+1:02d}','screen',screen['z'],slot_id=screen['slot_id'],text=screen['text'],box_ltrb=screen['box_ltrb'],clips=[])
        cc=cam['camera_clip'];track(sid+'-CAMERA','camera',None,base_camera=cam['base_camera'],clips=[clip(cc,'hold_terminal')] if cc else [])
        for g in o['reveal_groups']:track(sid+'-'+g['group_id'],'reveal',None,ordered_track_ids=g['ordered_track_ids'],step_frames=g['step_frames'],clips=[clip(g,'hold_visible')])
        for t in tp['transition_clips']:
            if t['scene_id']==sid:track(sid+'-TRANSITION','transition',None,from_scene_id=t['from_scene_id'],to_scene_id=t['to_scene_id'],color_hex=t['color_hex'],clips=[clip(t,'scene_end')])
        scenes.append({'scene_id':sid,'start_frame':a,'end_frame_exclusive':b,'narration_audio_id':c['narration_audio_id'],'narration_window_frames':c['narration_window_frames'],'tracks':tracks})
    # Preserve raw cues; no sample-clock claims. All source times here lie on exact frame boundaries.
    audio=[]
    for cue in tp['audio_cues']:
        aa,bb=[round(cue[k]*30) for k in ('planned_start_seconds','planned_end_seconds')];need(all(abs(cue[k]*30-f)<1e-7 for k,f in zip(('planned_start_seconds','planned_end_seconds'),(aa,bb))),'nonaligned cue')
        audio.append({'cue_id':f'AUDIO-CUE-{len(audio)+1:03d}','start_frame':aa,'end_frame_exclusive':bb,'cue':cue})
    sources={p:sha(ROOT/p) for p in SOURCE_PLANS+['07-motion-timeline/master-motion-index.json','01-motion-assets/motion-asset-register.json','01-motion-assets/alpha-bounds-index.json','01-motion-assets/anchor-pivot-mapping.json']}
    counts={'scenes':6,'tracks':sum(len(s['tracks']) for s in scenes),'motion_clips':clipn,'instant_boundaries':len(tp['boundaries']),'audio_cues':len(audio)}
    return {'document_id':'VINI-MOT-UNIFIED-PILOT-001','version':'1.0','stage':'TAHAP 26 — STEP 9','test_id':'TEST-006','status':'Plan Only','fps':30,'canvas_px':[1920,1080],'total_frames':1350,'duration_seconds':45,'duration_extension_frames':0,'protected_pause_frames':[1050,1200],'counts':counts,'source_sha256':sources,'storyboard_source':tp['storyboard_source'],'scenes':scenes,'boundaries':tp['boundaries'],'audio_cues':audio,'audio_enabled':False,'optional_sfx_enabled':False,'music_enabled':False,'subtitle_slot':None,'subtitle_review':'NOT_RUN','actual_outputs':[],'release_gate':'BLOCKED'}

def validate_conflicts(p,lib):
    """Structural/semantic guard for the STEP 9 fixed pilot contract, not a general scene compiler."""
    ps,mods=lib;need(p['fps']==30 and p['canvas_px']==[1920,1080] and isint(p['total_frames']) and p['total_frames']==1350 and p['duration_seconds']==45 and p['duration_extension_frames']==0,'timebase')
    need(p['protected_pause_frames']==[1050,1200] and p['release_gate']=='BLOCKED' and p['status']=='Plan Only' and p['actual_outputs']==[] and all(p[k] is False for k in ('audio_enabled','optional_sfx_enabled','music_enabled')),'pause/release/audio')
    pa,pb=p['protected_pause_frames'];cursor=0;scene_ids=set();track_ids=set();clip_ids=set();scenes={};kind_z={'background':0,'object':20,'character':30,'camera':None,'reveal':None,'transition':None,'screen':40}
    for sc in p['scenes']:
        a,b=sc['start_frame'],sc['end_frame_exclusive'];sid=sc['scene_id'];need(isint(a) and isint(b) and a==cursor and a<b<=1350 and sid not in scene_ids,'scene gap/overlap/id');cursor=b;scene_ids.add(sid);scenes[sid]=sc
        ns,ne=sc['narration_window_frames'];need(isint(ns) and isint(ne) and a<=ns<ne<=b and not overlap(ns,ne,pa,pb),'narration window')
        tracks={};kinds=[];group_members=set()
        for t in sc['tracks']:
            tid=t['track_id'];kind=t['kind'];need(tid not in track_ids and kind in kind_z,'track ID/kind');track_ids.add(tid);tracks[tid]=t;kinds.append(kind)
            need(t['z']==kind_z[kind] and t['start_frame']==a and t['end_frame_exclusive']==b,'layer/track interval')
            clips=t['clips'];need(isinstance(clips,list),'clip list');need(not clips if kind in ('background','screen') else len(clips)<=1 if kind in ('camera','object','reveal','transition') else True,'clip cardinality')
            if kind in ('reveal','transition'):need(len(clips)==1,'required clip')
            prev=a
            for c in clips:
                x,y=c['start_frame'],c['end_frame_exclusive'];mid=c['motion_id'];cid=c['clip_id'];need(cid not in clip_ids,'duplicate clip ID');clip_ids.add(cid);need(mid in ps,'unknown motion');r,pr=ps[mid];need(c['version']==r['version'],'preset version');need(isint(x) and isint(y) and a<=prev<=x<y<=b,'clip range/overlap');prev=y
                expected='object' if kind=='reveal' else kind;need(r['category']==expected,'track category mismatch')
                need(not overlap(a,b,pa,pb),'protected scene cannot have motion')
                n=pr['duration_frames'];policy={'character':'identity_after','object':'hold_terminal','camera':'hold_terminal','reveal':'hold_visible','transition':'scene_end'}[kind];need(c['terminal_policy']==policy,'terminal policy')
                if kind=='reveal':
                    need(pr['scope']=='ordered_group_visibility','reveal scope');g=dict(t,**{k:c[k] for k in ('start_frame','end_frame_exclusive')});mods['object'].validate_group(g,pr)
                else:
                    need(pr['scope']!='ordered_group_visibility' and n>0 and ((y-x)%n==0 if pr['playback']=='loop' else y-x==n),'clip duration/scope')
                if kind=='character':need(t['asset_id'] in pr['eligible_asset_ids'] and kf.resolve(lib,mid,0)['value']==IDENTITY and kf.resolve(lib,mid,n)['value']==IDENTITY,'character eligibility/identity return only')
                if kind=='object':need(t['asset_id'] in pr['eligible_asset_ids'],'object eligibility')
                if kind=='camera':need(pr['scope']=='camera_transform' and kf.resolve(lib,mid,0)['value']==t['base_camera'],'camera initial discontinuity/focus unsupported in pilot')
                if kind=='transition':mods['transition'].validate_window(pr,x,y,[a,b],[[pa,pb]], [sc['narration_window_frames']],True)
        need(kinds.count('background')==kinds.count('character')==kinds.count('camera')==1 and kinds.count('transition')<=1,'singleton tracks')
        for t in sc['tracks']:
            if t['kind']=='reveal':
                for tid in t['ordered_track_ids']:
                    need(tid in tracks and tracks[tid]['kind']=='object' and not tracks[tid]['clips'] and tid not in group_members,'reveal conflict');group_members.add(tid)
    need(cursor==1350 and len(scene_ids)==6,'scene coverage')
    bds=p['boundaries'];need(len(bds)==5,'boundary count')
    for i,(a,b,event) in enumerate(zip(p['scenes'],p['scenes'][1:],bds)):
        f=b['start_frame'];need(event['frame']==f and event['from_scene_id']==a['scene_id'] and event['to_scene_id']==b['scene_id'] and event['motion_id']=='MOT-TRANS-CUT-001' and event['duration_frames']==0 and not pa<=f<pb,'boundary conflict')
    ids=set()
    for rec in p['audio_cues']:
        c=rec['cue'];a,b=rec['start_frame'],rec['end_frame_exclusive'];need(rec['cue_id'] not in ids and c['scene_id'] in scenes and c['enabled'] is False and c['actual_file'] is None,'audio cue status');ids.add(rec['cue_id']);s=scenes[c['scene_id']];need(isint(a) and isint(b) and s['start_frame']<=a<b<=s['end_frame_exclusive'] and not overlap(a,b,pa,pb),'audio cue range')
    need(p['counts']=={'scenes':len(scene_ids),'tracks':len(track_ids),'motion_clips':len(clip_ids),'instant_boundaries':len(bds),'audio_cues':len(ids)},'counts')
    return p

def validate_plan(p,ctx):
    validate_conflicts(p,ctx['lib']);need(json.dumps(p,sort_keys=True,allow_nan=False)==json.dumps(compile_plan(ctx),sort_keys=True,allow_nan=False),'unified plan differs from approved source snapshots; version/review required');return p

def sample_validated(p,ctx,f):
    need(isint(f) and 0<=f<p['total_frames'],'frame outside project');lib=ctx['lib'];ps,mods=lib;cam=mods['camera'];char=mods['character'];sc=next(s for s in p['scenes'] if s['start_frame']<=f<s['end_frame_exclusive']);tracks=sc['tracks'];camera=next(t for t in tracks if t['kind']=='camera');camera_state=camera['base_camera'];cc=camera['clips'];active=[];visibility={};effect=kf.resolve(lib,'MOT-TRANS-CUT-001',0)['value'];source_frames={'B':f}
    if cc and f>=cc[0]['start_frame']:
        c=cc[0];camera_state=kf.resolve(lib,c['motion_id'],f-c['start_frame'])['value'];active.append({'clip_id':c['clip_id'],'phase':'active' if f<c['end_frame_exclusive'] else 'terminal_hold'})
    for t in tracks:
        if t['kind']=='reveal':
            c=t['clips'][0];visibility.update({tid:0 for tid in t['ordered_track_ids']} if f<c['start_frame'] else kf.resolve(lib,c['motion_id'],f-c['start_frame'],ordered_track_ids=t['ordered_track_ids'])['value']);
            if f>=c['start_frame']:active.append({'clip_id':c['clip_id'],'phase':'active' if f<c['end_frame_exclusive'] else 'terminal_hold'})
        if t['kind']=='transition':
            c=t['clips'][0]
            if c['start_frame']<=f<c['end_frame_exclusive']:effect=kf.resolve(lib,c['motion_id'],f-c['start_frame'])['value'];source_frames={'A':f};active.append({'clip_id':c['clip_id'],'phase':'active'})
    world=[];screen=[]
    for t in tracks:
        kind=t['kind'];tid=t['track_id'];z=t['z']
        if kind=='screen':screen.append({'track_id':tid,'slot_id':t['slot_id'],'text':t['text'],'z':z,'box_ltrb':t['box_ltrb'],'projected_bounds':cam.project(t['box_ltrb'],camera_state,z)});continue
        if kind not in ('background','character','object'):continue
        aid=t['asset_id'];a=ctx['assets'][aid];crop=ctx['bounds'][aid]['alpha_nonzero_bbox_ltrb'];pivot=ctx['pivots'][aid]['pivot_uv'];tr=copy.deepcopy(IDENTITY)
        if kind=='background':b=t['box_ltrb'];fitted=b
        else:
            for c in t['clips']:
                if kind=='character' and not c['start_frame']<=f<c['end_frame_exclusive']:continue
                local=max(0,min(f,c['end_frame_exclusive'])-c['start_frame']);tr=kf.resolve(lib,c['motion_id'],local)['value']
                if f>=c['start_frame']:active.append({'clip_id':c['clip_id'],'phase':'active' if f<c['end_frame_exclusive'] else 'terminal_hold'})
            if tid in visibility:tr['opacity']=visibility[tid]
            b=char.transformed_bounds(t['slot_xywh'],a['visible_size_px'],pivot,tr);fitted=char.transformed_bounds(t['slot_xywh'],a['visible_size_px'],pivot,IDENTITY)
        projected=cam.project(b,camera_state,z)
        if kind=='background':need(projected[0]<=1e-9 and projected[1]<=1e-9 and projected[2]>=1-1e-9 and projected[3]>=1-1e-9,'background gap')
        else:need(cam.safe(projected),'foreground clipping')
        world.append({'track_id':tid,'asset_id':aid,'repository_path':a['repository_path'],'source_sha256':a['sha256'],'crop_ltrb_px':crop,'pivot_uv':pivot,'z':z,'fitted_bounds_ltrb':fitted,'transform':tr,'world_bounds_ltrb':b,'projected_bounds':projected})
    world.sort(key=lambda t:t['z']);screen.sort(key=lambda t:t['z']);pause=p['protected_pause_frames'][0]<=f<p['protected_pause_frames'][1]
    if pause:need(not active and camera_state==CAMERA and sc['scene_id']=='SCENE-005' and all(t['transform']==IDENTITY for t in world),'protected pause state')
    cues=[r['cue_id'] for r in p['audio_cues'] if r['start_frame']<=f<r['end_frame_exclusive']]
    need(not pause or not cues,'protected audio window')
    return {'frame':f,'time_seconds':f/30,'scene_id':sc['scene_id'],'camera':camera_state,'world':world,'screen':screen,'transition':effect,'source_frames':source_frames,'boundary':next((b['boundary_id'] for b in p['boundaries'] if b['frame']==f),None),'active_or_held_clips':active,'planned_audio_cue_ids':cues,'audio_enabled':False,'protected_pause':pause,'rendered':False,'release_gate':'BLOCKED'}
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('frame',type=int);v=a.parse_args();ctx=context();p=validate_plan(read(DIR/'TEST-006-unified-motion-plan.json'),ctx);print(json.dumps(sample_validated(p,ctx,v.frame),indent=2))
