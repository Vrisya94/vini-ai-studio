"""Adapt validated STEP10 pilot and deterministic STEP11 plans. Not a general timeline editor."""
import copy,importlib.util,sys
from pathlib import Path
from asset_loader import need,read,sha_bytes,safe_path
sys.dont_write_bytecode=True
IDENTITY={'translate_xy':[0,0],'scale':1,'rotation_deg':0,'opacity':1}
def module(name,path):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
class Adapter:
    def __init__(self,root):
        self.root=Path(root).resolve();self.anim=self.root/'12-animation-system';self.folder=self.anim/'09-animation-engine'
        snap=read(self.folder/'engine-source-snapshot.json');need(snap['previous_animation_file_count']==174,'snapshot count')
        for p,h in snap['source_sha256'].items():need(sha_bytes(safe_path(self.root,p).read_bytes())==h,'source drift: '+p)
        self.sync=module('engine_sync10',self.anim/'07-motion-timeline/sample-audio-motion-sync.py');self.ctx=self.sync.context()
        self.generator=module('engine_gen11',self.anim/'08-animation-templates/production-plan-generator.py');self.lib=self.generator.load_library()
        self.bounds={x['asset_id']:x for x in read(self.anim/'01-motion-assets/alpha-bounds-index.json')['records']}
        self.cut=self.lib['kf'].resolve(self.lib['lib'],'MOT-TRANS-CUT-001',0)['value']
    def pilot(self):return self.ctx['plan']
    def validate(self,plan):
        if plan.get('document_id')=='VINI-MOT-AUD-SYNC-PILOT-001':need(plan==self.ctx['plan'],'pilot drift');return 'pilot'
        need(plan.get('document_id')=='VINI-MOT-PRODUCTION-DRAFT-001','unsupported plan schema');self.generator.validate(plan,self.lib);return 'generated'
    def sample(self,plan,kind,f):
        need(type(f) is int and 0<=f<plan['total_frames'],'invalid frame')
        if kind=='pilot':return self.sync.sample(self.ctx,f)['visual']
        need(kind=='generated','adapter mode');sc=next(s for s in plan['scenes'] if s['start_frame']<=f<s['end_frame_exclusive']);world=[];screen=[]
        for t in sc['tracks']:
            x,y,w,h=t['slot_xywh'];slot=[x,y,x+w,y+h]
            if t['kind']=='screen':screen.append({'track_id':t['track_id'],'text':t['text'],'z':t['z'],'box_ltrb':slot});continue
            aid=t['asset_id'];crop=self.bounds[aid]['alpha_nonzero_bbox_ltrb'];tr=copy.deepcopy(IDENTITY)
            c=next((c for c in sc['motion_clips'] if c['track_id']==t['track_id']),None)
            if c and c['start_frame']<=f<c['end_frame_exclusive']:tr=self.lib['kf'].resolve(self.lib['lib'],c['motion_id'],f-c['start_frame'])['value']
            ref=self.lib['lib'][1]['character'];fitted=slot if t['kind']=='background' else ref.transformed_bounds(t['slot_xywh'],t['visible_size_px'],t['pivot_uv'],IDENTITY)
            world.append({'track_id':t['track_id'],'asset_id':aid,'repository_path':t['repository_path'],'source_sha256':t['sha256'],'crop_ltrb_px':crop,'pivot_uv':t['pivot_uv'],'z':t['z'],'fitted_bounds_ltrb':fitted,'transform':tr})
        p=sc['protected_pause_frames'];pause=bool(p and p[0]<=f<p[1]);cues=[c['cue_id'] for c in plan['audio_cues'] if c['start_frame']<=f<c['end_frame_exclusive']]
        need(not pause or (all(t['transform']==IDENTITY for t in world) and not cues),'protected pause')
        return {'frame':f,'scene_id':sc['scene_id'],'world':sorted(world,key=lambda x:x['z']),'screen':screen,'camera':{'center_xy':[.5,.5],'zoom':1},'transition':copy.deepcopy(self.cut),'protected_pause':pause,'planned_audio_cue_ids':cues,'audio_enabled':False,'release_gate':'BLOCKED'}
