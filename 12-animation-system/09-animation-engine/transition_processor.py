"""Rasterize STEP8 composition instructions for opaque RGB source buffers."""
from PIL import Image,ImageColor
from asset_loader import need

def composite(effect,sources,size):
    W,H=size;mode=effect['mode'];need(effect['audio_trigger'] is False,'audio prohibited');p=effect['progress'];need(0<=p<=1,'transition progress')
    for im in sources.values():need(im.mode=='RGB' and im.size==tuple(size),'source buffer format')
    weights=effect['weights'];color=effect['color_hex'] or '#FFF4E0'
    if weights is not None:
        need(abs(sum(weights.values())-1)<1e-8 and all(0<=v<=1 for v in weights.values()),'blend weights')
        active=[(k,v) for k,v in weights.items() if v>0];need(1<=len(active)<=2,'blend contributors');tmp=None
        def source(k):
            nonlocal tmp
            if k=='color':tmp=Image.new('RGB',size,ImageColor.getrgb(color));return tmp
            need(k in sources,'missing transition buffer');return sources[k]
        try:
            a=source(active[0][0]);return a.copy() if len(active)==1 else Image.blend(a,source(active[1][0]),active[1][1])
        finally:
            if tmp:tmp.close()
    need(mode in ('slide_left','slide_right','wipe_left_to_right'),'unsupported transition');out=Image.new('RGB',size);coverage=[]
    for k,translated,clip in effect['rectangles']:
        need(k in sources,'missing transition buffer');x0,y0,x1,y1=[round(v*s) for v,s in zip(clip,(W,H,W,H))];tx=round(translated[0]*W);ty=round(translated[1]*H);need(0<=x0<=x1<=W and y0==0 and y1==H,'clip rect');coverage.append((x0,x1))
        # Derive integer translation from shared rounded boundary, including half-pixel ties.
        if mode=='slide_left':tx=x1-W if k=='A' else x0
        elif mode=='slide_right':tx=x1-W if k=='B' else x0
        else:tx=0
        if x1>x0:
            need(0<=x0-tx<x1-tx<=W and 0<=-ty<H and H-ty<=H,'source rectangle');piece=sources[k].crop((x0-tx,-ty,x1-tx,H-ty));out.paste(piece,(x0,0));piece.close()
    coverage.sort();need(coverage[0][0]==0 and coverage[-1][1]==W and all(a[1]==b[0] for a,b in zip(coverage,coverage[1:])),'transition coverage');return out
