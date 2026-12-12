"""Verified read-only PNG loader. No network or asset mutation."""
import hashlib, io, json
from pathlib import Path
from collections import OrderedDict
from PIL import Image

def need(ok,msg):
    if not ok: raise ValueError(msg)
def sha_bytes(b): return hashlib.sha256(b).hexdigest()
def read(p): return json.loads(Path(p).read_text(encoding='utf8'))
def safe_path(root,rel):
    p=(root/rel).resolve();need(p.is_relative_to(root.resolve()) and p.is_file(),'missing/unsafe source: '+str(rel));return p
class AssetLoader:
    def __init__(self,root,max_bytes=64*1024*1024):
        self.root=Path(root).resolve();self.max_bytes=max_bytes;self.cache=OrderedDict();self.cache_bytes=0;self.peak_cache_bytes=0;self.loaded=set()
        rows=read(self.root/'10-asset-index/master-asset-index.json')['assets'];self.assets={x['id']:x for x in rows}
        rows2=read(self.root/'12-animation-system/01-motion-assets/alpha-bounds-index.json')['records'];self.bounds={x['asset_id']:x for x in rows2}
        need(len(rows)==len(self.assets)==len(rows2)==len(self.bounds)==282 and self.assets.keys()==self.bounds.keys(),'asset inventory')
    def get(self,aid,rel,digest,crop):
        need(aid in self.assets,'unknown asset');v=self.assets[aid];b=self.bounds[aid]
        need(rel==v['repository_path'] and digest==v['sha256'] and list(crop)==b['alpha_nonzero_bbox_ltrb'],'asset binding mismatch')
        if aid in self.cache:self.cache.move_to_end(aid);return self.cache[aid]
        path=safe_path(self.root,rel);need(path.stat().st_size==v['bytes'] and v['bytes']<=32*1024*1024,'PNG file size')
        data=path.read_bytes();need(sha_bytes(data)==digest,'PNG checksum mismatch: '+aid)
        with Image.open(io.BytesIO(data)) as im:
            need(im.format=='PNG' and im.size==(v['width'],v['height']) and im.width*im.height<=16_000_000 and getattr(im,'n_frames',1)==1,'PNG format/dimensions')
            im.load();rgba=im.convert('RGBA');need(rgba.getchannel('A').getbbox()==tuple(crop),'alpha bounds mismatch');out=rgba.crop(tuple(crop));rgba.close()
        if v['category']=='background':need(out.getchannel('A').getextrema()==(255,255),'background transparency')
        n=out.width*out.height*4;need(n<=self.max_bytes,'asset exceeds decoded cache budget')
        while self.cache_bytes+n>self.max_bytes:
            _,old=self.cache.popitem(last=False);self.cache_bytes-=old.width*old.height*4;old.close()
        self.cache[aid]=out;self.cache_bytes+=n;self.peak_cache_bytes=max(self.cache_bytes,self.peak_cache_bytes);self.loaded.add(aid);return out
    def close(self):
        for im in self.cache.values():im.close()
        self.cache.clear();self.cache_bytes=0
