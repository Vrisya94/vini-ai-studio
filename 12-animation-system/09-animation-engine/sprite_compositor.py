"""Inverse affine rasterization: fit, pivot, rotation clockwise, translation, camera."""
import math
from PIL import Image
from asset_loader import need

from camera_processor import camera_point
def place(canvas,im,layer,camera):
    W,H=canvas.size;tr=layer['transform'];l,t,r,b=layer['fitted_bounds_ltrb'];fw=(r-l)*W;fh=(b-t)*H;u,v=layer['pivot_uv'];px=(l*W+u*fw);py=(t*H+v*fh);dx,dy=tr['translate_xy'];z=camera['zoom'];s=tr['scale'];angle=math.radians(tr['rotation_deg']);co,si=math.cos(angle),math.sin(angle);op=tr['opacity']
    need(fw>0 and fh>0 and s>0 and 0<=op<=1 and all(math.isfinite(k) for k in (fw,fh,s,op,angle,dx,dy)),'sprite transform')
    if op==0:return
    # Source pixel-edge coordinates -> screen affine. Inverse sampled directly; no intermediate stretched sprite.
    a=z*s*co*fw/im.width;b1=-z*s*si*fh/im.height;d=z*s*si*fw/im.width;e=z*s*co*fh/im.height
    ox,oy=camera_point(px+dx*W,py+dy*H,camera,W,H);tx=ox-a*u*im.width-b1*v*im.height;ty=oy-d*u*im.width-e*v*im.height
    det=a*e-b1*d;need(det>0,'singular transform');ia,ib,id_,ie=e/det,-b1/det,-d/det,a/det
    pts=[(a*x+b1*y+tx,d*x+e*y+ty) for x,y in [(0,0),(im.width,0),(0,im.height),(im.width,im.height)]]
    x0=max(0,math.floor(min(x for x,y in pts))-2);y0=max(0,math.floor(min(y for x,y in pts))-2);x1=min(W,math.ceil(max(x for x,y in pts))+2);y1=min(H,math.ceil(max(y for x,y in pts))+2)
    if x0>=x1 or y0>=y1:return
    patch=im.transform((x1-x0,y1-y0),Image.Transform.AFFINE,(ia,ib,ia*(x0-tx)+ib*(y0-ty),id_,ie,id_*(x0-tx)+ie*(y0-ty)),resample=Image.Resampling.BICUBIC)
    if op!=1:patch.putalpha(patch.getchannel('A').point([round(i*op) for i in range(256)]))
    canvas.alpha_composite(patch,(x0,y0));patch.close()
def world_buffer(state,loader,size):
    canvas=Image.new('RGBA',tuple(size),(0,0,0,0))
    try:
        for layer in sorted(state['world'],key=lambda x:x['z']):
            if layer['transform']['opacity']==0:continue
            im=loader.get(layer['asset_id'],layer['repository_path'],layer['source_sha256'],layer['crop_ltrb_px']);place(canvas,im,layer,state['camera'])
        need(canvas.getchannel('A').getextrema()==(255,255),'uncovered world canvas');return canvas.convert('RGB')
    finally:canvas.close()
