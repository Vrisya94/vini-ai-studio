"""Additive STEP13 renderer: same verified plan, optional scoped panel. Silent drafts only."""
from PIL import Image
from asset_loader import need
from frame_renderer import Engine
from sprite_compositor import place
from text_layer import draw_text
from transition_processor import composite
from educational_content_panel import enabled,draw_panel

class QCSession:
    def __init__(self,engine,plan,profile=None):
        self.base=engine.session(plan,profile);self.e=engine;self.size=self.base.size;self.total=self.base.total
    def state(self,f):return self.e.adapter.sample(self.base.plan,self.base.kind,f)
    def render(self,f,panel=True):
        s=self.state(f);need(s['audio_enabled'] is False and s['release_gate']=='BLOCKED','release guard')
        effect=s['transition'];mode=effect['mode'];need(mode in ('cut','fade_in','fade_out'),'unsupported scheduled transition')
        with Image.new('RGBA',self.size) as canvas:
            info=None
            for t in sorted(s['world'],key=lambda x:x['z']):
                if panel and enabled(self.base) and info is None and t['z']>10:info=draw_panel(canvas,s)
                if t['transform']['opacity']==0:continue
                im=self.e.loader.get(t['asset_id'],t['repository_path'],t['source_sha256'],t['crop_ltrb_px']);place(canvas,im,t,s['camera'])
            need(canvas.getchannel('A').getextrema()==(255,255),'background coverage')
            with canvas.convert('RGB') as rgb:
                text=draw_text(rgb,s['screen'],self.e.font);out=composite(effect,{'A' if mode=='fade_out' else 'B':rgb},self.size)
        return out,{'frame':f,'scene_id':s['scene_id'],'panel':info,'text_layout':text,'actual_audio_enabled':False,'subtitle_enabled':False,'release_gate':'BLOCKED'}
