"""STEP13 opt-in draft renderer. Original STEP12 modules and plans remain unchanged."""
from pathlib import Path
import math
from PIL import Image,ImageDraw
from asset_loader import need,read,sha_bytes,safe_path
from frame_renderer import Engine
from sprite_compositor import place
from camera_processor import camera_point
from text_layer import draw_text
from transition_processor import composite

def corners(layer,camera,size=(1920,1080)):
    W,H=size;l,t,r,b=layer['fitted_bounds_ltrb'];u,v=layer['pivot_uv'];px=(l+u*(r-l))*W;py=(t+v*(b-t))*H;tr=layer['transform'];s=tr['scale'];a=math.radians(tr['rotation_deg']);dx,dy=tr['translate_xy'];out=[]
    for x,y in [(l,t),(r,t),(r,b),(l,b)]:
        x,y=x*W-px,y*H-py
        out.append(camera_point(px+s*(x*math.cos(a)-y*math.sin(a))+dx*W,py+s*(x*math.sin(a)+y*math.cos(a))+dy*H,camera,W,H))
    return out

def bounds(layer,camera,size=(1920,1080)):
    p=corners(layer,camera,size);return [min(x for x,y in p),min(y for x,y in p),max(x for x,y in p),max(y for x,y in p)]

def intersects(a,b):return min(a[2],b[2])>max(a[0],b[0])+1e-7 and min(a[3],b[3])>max(a[1],b[1])+1e-7

def panel_box(state,cfg,size):
    W,H=size;l,t,r,b=cfg['slot_ltrb'];c=state['camera'];need(c=={'center_xy':[.5,.5],'zoom':1},'number panel supports identity camera only');p=[l*W,t*H,r*W,b*H]
    need(.05*W<=p[0]<p[2]<=.95*W and .05*H<=p[1]<p[3]<=.95*H,'panel safe area')
    objects=[x for x in state['world'] if x['z']==20];need(len(objects)==1 and objects[0]['asset_id'].startswith('GFX-NUMBER-'),'number object required');a=bounds(objects[0],c,size);need(p[0]+2<=a[0] and p[1]+2<=a[1] and a[2]<=p[2]-2 and a[3]<=p[3]-2,'object outside panel')
    for x in state['world']:
        if x['z']==30:need(not intersects(p,bounds(x,c,size)),'panel overlaps character')
    for x in state['screen']:need(not intersects(p,[v*k for v,k in zip(x['box_ltrb'],[W,H,W,H])]),'panel overlaps text')
    return [round(v) for v in p]

class QCSession:
    def __init__(self,engine,plan,profile=None):
        self.base=engine.session(plan,profile);self.e=engine;self.plan=self.base.plan;self.kind=self.base.kind;self.size=self.base.size;self.total=self.base.total;self.profile=self.base.profile;self.panel=read(engine.dir/'educational-content-panel.json');self.enabled=self.kind=='generated' and self.plan['brief']['template_id']==self.panel['template_id']
        need(self.panel=={'document_id':'VINI-MOT-QC-PANEL-001','version':'1.0','template_id':'TPL-ANIM-NUMBER-001','z':10,'space':'world','slot_ltrb':[.41,.23,.91,.72],'fill_hex':'#FFF4E0','outline_hex':'#BCA77D','min_dark_core_contrast_p10':4.5,'dark_core_max_relative_luminance':.15,'min_alpha':250,'pilot_enabled':False,'release_gate':'BLOCKED'},'panel configuration drift')
    def state(self,f):return self.e.adapter.sample(self.plan,self.kind,f)
    def render(self,f):
        if not self.enabled:
            im,m=self.base.render(f);m['content_panel']=None;return im,m
        st=self.state(f);need(st['audio_enabled'] is False and st['release_gate']=='BLOCKED' and st['transition']['mode']=='cut','panel render gate');box=panel_box(st,self.panel,self.size);im=Image.new('RGBA',self.size)
        try:
            for layer in sorted(st['world'],key=lambda x:x['z']):
                if layer['z']==0:
                    self.place(im,layer,st);d=ImageDraw.Draw(im);x,y,r,b=box;d.rectangle((x,y,r-1,b-1),fill=self.panel['fill_hex'],outline=self.panel['outline_hex'],width=max(1,round(self.size[1]/540)))
                else:self.place(im,layer,st)
            need(im.getchannel('A').getextrema()==(255,255),'uncovered world');rgb=im.convert('RGB')
            try:text=draw_text(rgb,st['screen'],self.e.font);out=composite(st['transition'],{'B':rgb},self.size)
            finally:rgb.close()
        finally:im.close()
        return out,{'frame':f,'scene_id':st['scene_id'],'camera':st['camera'],'transition':'cut','protected_pause':st['protected_pause'],'planned_audio_cue_ids':st['planned_audio_cue_ids'],'text_layout':text,'content_panel':{'z':10,'box_px':box,'fill_hex':self.panel['fill_hex']},'actual_audio_enabled':False,'subtitle_enabled':False,'release_gate':'BLOCKED'}
    def place(self,im,layer,st):
        if layer['transform']['opacity']>0:place(im,self.e.loader.get(layer['asset_id'],layer['repository_path'],layer['source_sha256'],layer['crop_ltrb_px']),layer,st['camera'])

def verify_snapshot(root):
    root=Path(root).resolve();s=read(root/'12-animation-system/09-animation-engine/qc-source-snapshot.json');need(s['previous_animation_file_count']==192 and len(s['source_sha256'])==195,'snapshot count')
    for p,h in s['source_sha256'].items():need(sha_bytes(safe_path(root,p).read_bytes())==h,'source drift '+p)
    return len(s['source_sha256'])
