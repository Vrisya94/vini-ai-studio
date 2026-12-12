"""Measured QC, not release authorization. Requires tested Pillow/NumPy runtime."""
import io,math,hashlib
from pathlib import Path
import numpy as np
from PIL import Image,ImageColor
from asset_loader import need,sha_bytes
from qc_renderer import bounds,corners,intersects,panel_box

def frame_integrity(path,expected_size,sha,pixel_sha):
    p=Path(path);need(p.stat().st_size<=32*1024*1024,'PNG byte limit');data=p.read_bytes();need(sha_bytes(data)==sha,'PNG checksum');
    with Image.open(io.BytesIO(data)) as im:
        need(im.format=='PNG' and im.mode=='RGB' and im.size==tuple(expected_size) and getattr(im,'n_frames',1)==1,'frame format/size');im.verify()
    with Image.open(io.BytesIO(data)) as im:
        im.load();need(sha_bytes(im.tobytes())==pixel_sha,'pixel checksum')
    return True

def luminance(rgb):
    a=np.asarray(rgb,dtype=np.float64)/255;a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);return a@np.array([.2126,.7152,.0722])
def contrast(a,b):return (np.maximum(a,b)+.05)/(np.minimum(a,b)+.05)

def text_qc(meta,size):
    W,H=size;ratio=float(contrast(luminance(ImageColor.getrgb('#24463A')),luminance(ImageColor.getrgb('#FFF4E0'))));need(ratio>=4.5,'text palette contrast');
    for t in meta['text_layout']:
        x,y,r,b=t['slot_px'];need(0<=x<r<=W and 0<=y<b<=H and t['font_px']>=max(12,round(H*.022)) and t['lines']>0,'text fitting')
    return ratio

def number_contrast(session,f):
    st=session.state(f);need(session.enabled,'number template required');size=session.size;bg=Image.new('RGBA',size);fg=Image.new('RGBA',size)
    try:
        for layer in st['world']:
            if layer['z']==0:session.place(bg,layer,st)
            if layer['z']==20:session.place(fg,layer,st)
        a=np.asarray(fg);b=np.asarray(bg);lum=luminance(a[:,:,:3]);mask=(a[:,:,3]>=250)&(lum<=.15);need(int(mask.sum())>=100,'insufficient dark opaque core pixels');x,y,r,bt=panel_box(st,session.panel,size);yy,xx=np.where(mask);need(xx.min()>=x+2 and xx.max()<r-2 and yy.min()>=y+2 and yy.max()<bt-2,'core outside panel interior')
        before=contrast(lum[mask],luminance(b[:,:,:3])[mask]);after=contrast(lum[mask],luminance(ImageColor.getrgb(session.panel['fill_hex'])));return {'frame':f,'asset_id':next(l['asset_id'] for l in st['world'] if l['z']==20),'dark_core_pixels':int(mask.sum()),'before_p10':float(np.percentile(before,10)),'after_p10':float(np.percentile(after,10)),'before_median':float(np.median(before)),'after_median':float(np.median(after)),'before_fraction_ge_4_5':float(np.mean(before>=4.5)),'after_fraction_ge_4_5':float(np.mean(after>=4.5))}
    finally:bg.close();fg.close()

def inspect_state(st,prev=None):
    W,H=1920,1080;c=st['camera'];need(st['audio_enabled'] is False and st['release_gate']=='BLOCKED','release guard');need(1<=c['zoom']<=1.12,'zoom range');cx,cy=c['center_xy'];need(all(.5/c['zoom']-1e-8<=v<=1-.5/c['zoom']+1e-8 for v in (cx,cy)),'background coverage');fg=[]
    for l in st['world']:
        if l['z']==0 or l['transform']['opacity']==0:continue
        b=bounds(l,c);need(b[0]>=.05*W-1e-6 and b[1]>=.05*H-1e-6 and b[2]<=.95*W+1e-6 and b[3]<=.95*H+1e-6,'safe area');fg.append((l,b))
    for l,b in fg:
        for s in st['screen']:need(not intersects(b,[x*k for x,k in zip(s['box_ltrb'],[W,H,W,H])]),'foreground/text overlap')
    delta=0.;zoom_delta=0.
    if prev is not None and prev['scene_id']==st['scene_id']:
        zoom_delta=abs(c['zoom']-prev['camera']['zoom']);need(zoom_delta<=.01,'zoom continuity');old={l['track_id']:l for l in prev['world'] if l['transform']['opacity']>0 and l['z']!=0}
        for l,b in fg:
            q=old.get(l['track_id']);
            if q is None or q['asset_id']!=l['asset_id']:continue
            delta=max(delta,max(math.dist(x,y) for x,y in zip(corners(q,prev['camera']),corners(l,c))))
        need(delta<=30,'corner motion continuity')
    if st['protected_pause']:
        need(not st['planned_audio_cue_ids'] and st['transition']['mode']=='cut' and c=={'center_xy':[.5,.5],'zoom':1},'protected pause control');need(all(l['transform']=={'translate_xy':[0,0],'scale':1,'rotation_deg':0,'opacity':1} for l in st['world']),'protected pause transform')
        if prev is not None and prev['protected_pause'] and prev['scene_id']==st['scene_id']:need(all(st[k]==prev[k] for k in ('world','screen','camera','transition')),'protected pause drift')
    return {'visible_foreground':len(fg),'max_corner_step_px':delta,'zoom_step':zoom_delta,'protected':st['protected_pause']}

def release_gate():return {'status':'BLOCKED','actual_audio':'NOT_RUN','final_subtitle':'NOT_RUN','font_rights':'PENDING','asset_and_output_rights':'PENDING','human_visual_review':'PENDING','full_sequence_pixel_qc':'NOT_RUN','cloud_deployment':'NOT_RUN','mp4':'NOT_RUN','automatic_approval':False}
