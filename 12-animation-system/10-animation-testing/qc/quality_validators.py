"""Read-only visual, raster, geometry, continuity and contrast QC helpers."""
import math,hashlib,io
from PIL import Image
from asset_loader import need,sha_bytes
from sprite_compositor import place
from educational_content_panel import draw_panel,PANEL,enabled

def overlap(a,b):return min(a[2],b[2])>max(a[0],b[0])+1e-8 and min(a[3],b[3])>max(a[1],b[1])+1e-8

def projected(t,c):
    l,a,r,b=t['fitted_bounds_ltrb'];u,v=t['pivot_uv'];tr=t['transform'];W,H=1920,1080;px=l+(r-l)*u;py=a+(b-a)*v;d=math.radians(tr['rotation_deg']);co,si=math.cos(d),math.sin(d);scale=tr['scale'];dx,dy=tr['translate_xy'];cx,cy=c['center_xy'];z=c['zoom'];pts=[]
    for x,y in [(l,a),(r,a),(l,b),(r,b)]:
        x0=(x-px)*W*scale;y0=(y-py)*H*scale;pts.append((.5+z*(px+(x0*co-y0*si)/W+dx-cx),.5+z*(py+(x0*si+y0*co)/H+dy-cy)))
    return [min(x for x,y in pts),min(y for x,y in pts),max(x for x,y in pts),max(y for x,y in pts)]

def visual_state(s,panel=False):
    c=s['camera'];need(1<=c['zoom']<=1.12,'camera zoom');fg=[];screens=[x['box_ltrb'] for x in s['screen']];bg=[]
    for t in s['world']:
        if t['transform']['opacity']==0:continue
        p=projected(t,c)
        if t['z']==0:bg.append(p);continue
        need(all(math.isfinite(x) for x in p) and p[0]>=.05-1e-8 and p[1]>=.05-1e-8 and p[2]<=.95+1e-8 and p[3]<=.95+1e-8,'foreground safe area')
        need(not any(overlap(p,b) for b in screens),'foreground/screen overlap');fg.append((t,p))
        if panel and t['z']==20:
            q=PANEL['box_ltrb'];need(p[0]>=q[0]+.005 and p[1]>=q[1]+.005 and p[2]<=q[2]-.005 and p[3]<=q[3]-.005,'object outside panel interior')
    need(len(bg)==1 and bg[0][0]<=1e-8 and bg[0][1]<=1e-8 and bg[0][2]>=1-1e-8 and bg[0][3]>=1-1e-8,'background coverage')
    if panel:need(not any(overlap(PANEL['box_ltrb'],b) for b in screens+[p for t,p in fg if t['z']==30]),'panel overlap')
    return min([min(p[0],p[1],1-p[2],1-p[3]) for _,p in fg] or [1]),len(fg)

def frame_integrity(data,size,digest=None):
    if digest is not None:need(sha_bytes(data)==digest,'PNG checksum')
    with Image.open(io.BytesIO(data)) as im:
        need(im.format=='PNG' and im.mode=='RGB' and im.size==tuple(size) and getattr(im,'n_frames',1)==1,'frame format');im.verify()
    with Image.open(io.BytesIO(data)) as im:im.load();return sha_bytes(im.tobytes())

def lum(rgb):
    v=[x/255 for x in rgb];v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v];return sum(a*b for a,b in zip(v,[.2126,.7152,.0722]))
def contrast(a,b):
    x,y=sorted((lum(a),lum(b)));return (y+.05)/(x+.05)

def number_contrast(q,f,panel):
    """Rasterize the object alone, measure opaque dark-core pixels against exact underlying background.
    Proxy only: excludes antialiasing, highlights, and light/dark outline evaluation."""
    s=q.state(f);need(enabled(q.base),'number-only metric');obj=next(t for t in s['world'] if t['z']==20);bg=next(t for t in s['world'] if t['z']==0)
    with Image.new('RGBA',q.size) as back, Image.new('RGBA',q.size) as mask:
        for dst,t in [(back,bg),(mask,obj)]:place(dst,q.e.loader.get(t['asset_id'],t['repository_path'],t['source_sha256'],t['crop_ltrb_px']),t,s['camera'])
        if panel:draw_panel(back,s)
        box=mask.getchannel('A').getbbox();values=[]
        with mask.crop(box) as m,back.crop(box) as b:
            for a,under in zip(m.getdata(),b.getdata()):
                if a[3]>=250 and lum(a[:3])<=.18:values.append(contrast(a[:3],under[:3]))
        need(bool(values),'no eligible core pixels');values.sort();return {'asset_id':obj['asset_id'],'frame':f,'eligible_pixels':len(values),'p10_ratio':round(values[int(.1*(len(values)-1))],3),'fraction_at_least_4_5':round(sum(v>=4.5 for v in values)/len(values),5)}

def continuity(a,b):
    """Same-scene adjacent numeric state changes; reveal onset intentionally exempt."""
    if a['scene_id']!=b['scene_id']:return
    need(abs(a['camera']['zoom']-b['camera']['zoom'])<=.01,'zoom discontinuity')
    A={t['track_id']:t for t in a['world']};B={t['track_id']:t for t in b['world']}
    need(A.keys()==B.keys(),'track discontinuity')
    for k,t in A.items():
        x,y=t['transform'],B[k]['transform'];need(t['asset_id']==B[k]['asset_id'],'pose jump');need(max(abs(i-j) for i,j in zip(x['translate_xy'],y['translate_xy']))<=.02 and abs(x['scale']-y['scale'])<=.03 and abs(x['rotation_deg']-y['rotation_deg'])<=3,'motion discontinuity')
        if x['opacity']!=y['opacity']:need(b['frame']==690 and B[k]['asset_id']=='GFX-FRUIT-APPLE' and x['opacity']==0 and y['opacity']==1,'unexpected visibility jump')
    need(a['screen']==b['screen'],'screen jump')

def pause_signature(s):
    need(s['protected_pause'] and not s['planned_audio_cue_ids'] and s['audio_enabled'] is False,'protected schedule');return (s['world'],s['screen'],s['camera'],s['transition'])
