"""Render approved schema shapes as silent draft RGB PNG frames, never release."""
import copy,hashlib,sys
from pathlib import Path
from PIL import Image
from asset_loader import AssetLoader,need,read,sha_bytes
from timeline_adapter import Adapter
from sprite_compositor import world_buffer
from text_layer import draw_text
from transition_processor import composite
sys.dont_write_bytecode=True
class Engine:
    def __init__(self,root,font_path):
        self.root=Path(root).resolve();self.dir=self.root/'12-animation-system/09-animation-engine';self.config=read(self.dir/'runtime-config.json');need(self.config['profiles']=={'lite':[960,540],'standard':[1280,720],'full_hd':[1920,1080]} and self.config['max_frames_per_job']==120 and self.config['decoded_cache_bytes']==67108864 and self.config['max_world_buffers']==2 and self.config['fps']==30 and self.config['release_gate']=='BLOCKED' and all(self.config[k] is False for k in ('audio_enabled','subtitle_enabled','cloud_enabled','network_required')),'runtime configuration')
        self.font=Path(font_path).resolve();need(self.font.is_file() and self.font.stat().st_size<=16*1024*1024,'runtime font required');self.font_sha256=sha_bytes(self.font.read_bytes());self.adapter=Adapter(self.root);self.loader=AssetLoader(self.root,self.config['decoded_cache_bytes'])
    def session(self,plan,profile=None):return Session(self,plan,profile)
    def close(self):self.loader.close()
class Session:
    def __init__(self,engine,plan,profile):
        self.e=engine;self.plan=copy.deepcopy(plan);self.kind=engine.adapter.validate(self.plan);self.profile=profile or ('lite' if self.kind=='pilot' else self.plan['brief']['output_profile']);need(self.profile in engine.config['profiles'],'unsupported profile');self.size=tuple(engine.config['profiles'][self.profile]);self.total=self.plan['total_frames']
    def render(self,f):
        state=self.e.adapter.sample(self.plan,self.kind,f);need(state['audio_enabled'] is False and state['release_gate']=='BLOCKED','release/audio guard');effect=state['transition'];mode=effect['mode'];need(mode in ('cut','fade_out','fade_in'),'two-world transitions are processor fixtures only; unsupported in production plans')
        im=world_buffer(state,self.e.loader,self.size)
        try:
            text=draw_text(im,state['screen'],self.e.font)
            result=composite(effect,{'A' if mode=='fade_out' else 'B':im},self.size)
        finally:im.close()
        return result,{'frame':f,'scene_id':state['scene_id'],'protected_pause':state['protected_pause'],'transition':mode,'camera':state['camera'],'text_layout':text,'planned_audio_cue_ids':state['planned_audio_cue_ids'],'actual_audio_enabled':False,'subtitle_enabled':False,'release_gate':'BLOCKED'}
