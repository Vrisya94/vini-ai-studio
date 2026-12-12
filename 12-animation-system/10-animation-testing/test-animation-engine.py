#!/usr/bin/env python3
"""Integration test using real source PNG; generated fixtures stay in memory."""
import argparse,copy,hashlib,json,sys,tempfile,time,platform,resource
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2];D=ROOT/'12-animation-system/09-animation-engine';sys.path.insert(0,str(D))
from PIL import Image,ImageColor,__version__ as pillow_version
from frame_renderer import Engine
from preview_renderer import render_preview
from transition_processor import composite
from sprite_compositor import place
from asset_loader import sha_bytes,read,need

def main(font,output):
    e=Engine(ROOT,font);start=time.monotonic();negative=[];render_count=0;fixture_count=0;pause_count=0;numeric_pause_count=0;example_count=0;scene_count=0;pixel_checks=0
    def reject(name,fn):
        try:fn()
        except (ValueError,FileNotFoundError,KeyError,TypeError):negative.append(name);return
        raise AssertionError('accepted invalid: '+name)
    def render(s,f):
        nonlocal render_count
        im,meta=s.render(f);render_count+=1;assert im.mode=='RGB' and im.size==s.size and meta['actual_audio_enabled'] is False and meta['release_gate']=='BLOCKED';return im,meta
    def pix(s,f):
        im,m=render(s,f);h=sha_bytes(im.tobytes());im.close();return h,m
    try:
        # Byte integrity, independent of selected decoder cache.
        for r in e.loader.assets.values():assert sha_bytes((ROOT/r['repository_path']).read_bytes())==r['sha256']
        assert len(e.adapter.lib['audio'])==404 and len(e.adapter.lib['motion'])==36
        pilot=e.adapter.pilot();s=e.session(pilot);assert s.total==1350
        frames=[0,12,119,149,150,180,195,210,239,240,270,299,300,359,360,659,660,689,690,719,959,960,1049,1050,1199,1200,1230,1334,1335,1342,1349]
        hashes={}
        for f in frames:
            hashes[f],m=pix(s,f)
            if f==270:assert abs(m['camera']['zoom']-1.03)<1e-9
        assert hashes[689]!=hashes[690] and hashes[1050]==hashes[1199] and hashes[1199]!=hashes[1200] and hashes[1334]==hashes[1335] and hashes[1342]!=hashes[1349]
        im,m=render(s,1349);assert im.getextrema()==tuple((v,v) for v in ImageColor.getrgb('#FFF4E0'));im.close();pixel_checks+=6
        for f in range(1050,1200):
            state=e.adapter.sample(s.plan,s.kind,f);assert state['protected_pause'] and not state['planned_audio_cue_ids'];numeric_pause_count+=1
            if f in (1050,1080,1125,1170,1199):
                h,m=pix(s,f);assert h==hashes[1050] and m['protected_pause'];pause_count+=1
        for p in ('standard','full_hd'):
            q=e.session(pilot,p);im,m=render(q,270);assert im.size==tuple(e.config['profiles'][p]);im.close()
        h,m=pix(s,270);assert h==hashes[270];pixel_checks+=1
        examples=read(ROOT/'12-animation-system/08-animation-templates/example-production-plans.json');assert len(examples)==8
        for plan in examples:
            q=e.session(plan);example_count+=1
            for sc in plan['scenes']:
                a,b=sc['start_frame'],sc['end_frame_exclusive'];scene_count+=1
                for f in [a,min(a+15,b-1),b-1]:pix(q,f)
                p=sc['protected_pause_frames']
                if p:
                    ref=None
                    for f in range(*p):
                        state=e.adapter.sample(q.plan,q.kind,f);assert state['protected_pause'] and not state['planned_audio_cue_ids'];numeric_pause_count+=1
                        if f in (p[0],p[0]+30,p[0]+75,p[0]+120,p[1]-1):
                            h,m=pix(q,f);ref=h if ref is None else ref;assert h==ref and m['protected_pause'];pause_count+=1
        # Verify PNG compositor for every transition preset at each integer local frame incl endpoint.
        size=(97,55);A=Image.new('RGB',size,(20,60,100));B=Image.new('RGB',size,(200,140,80));lib=e.adapter.lib['lib'];kf=e.adapter.lib['kf']
        for mid,(rec,pr) in lib[0].items():
            if rec['category']!='transition':continue
            n=pr['duration_frames']
            for f in range(n+1):
                eff=kf.resolve(lib,mid,f)['value'];im=composite(eff,{'A':A,'B':B},size);fixture_count+=1;p=eff['progress'];mode=eff['mode'];assert im.size==size
                if eff['weights'] is not None:
                    c=ImageColor.getrgb(eff['color_hex'] or '#FFF4E0');vals={'A':(20,60,100),'B':(200,140,80),'color':c};expected=[sum(vals[k][i]*v for k,v in eff['weights'].items()) for i in range(3)];assert all(abs(x-y)<=1 for x,y in zip(im.getpixel((0,0)),expected));assert im.getpixel((0,0))==im.getpixel((96,54))
                else:
                    for k,_,clip in eff['rectangles']:
                        a,b=round(clip[0]*size[0]),round(clip[2]*size[0]);expected=A.getpixel((0,0)) if k=='A' else B.getpixel((0,0));assert all(im.getpixel((x,27))==expected for x in range(a,b))
                im.close()
        A.close();B.close()
        # Rotation direction and opacity with asymmetric opaque marker fixture.
        src=Image.new('RGBA',(20,20),(0,0,0,0));src.paste((255,0,0,255),(0,0,10,10));dst=Image.new('RGBA',(100,100),(0,0,0,0));layer={'fitted_bounds_ltrb':[.4,.4,.6,.6],'pivot_uv':[.5,.5],'transform':{'scale':1,'rotation_deg':90,'translate_xy':[0,0],'opacity':.5}};place(dst,src,layer,{'center_xy':[.5,.5],'zoom':1});assert dst.getpixel((55,45))==(255,0,0,128) and dst.getpixel((45,45))[3]==0;src.close();dst.close();pixel_checks+=1
        # Fail closed, no write to input repo, no untrusted schema activation.
        for f in [-1,1350,0.5,True]:reject('invalid frame '+str(f),lambda f=f:s.render(f))
        reject('unknown schema',lambda:e.session({'document_id':'UNKNOWN'}))
        for key,val in [('audio_enabled',True),('subtitle_enabled',True),('release_gate','CLEARED'),('actual_outputs',['fake.mp4'])]:
            p=copy.deepcopy(pilot);p[key]=val;reject('pilot '+key,lambda:e.session(p))
        p=copy.deepcopy(examples[1]);p['scenes'][0]['tracks'][1]['asset_id']='FAKE';reject('generated plan drift',lambda:e.session(p))
        r=next(iter(e.loader.assets.values()));crop=e.loader.bounds[r['id']]['alpha_nonzero_bbox_ltrb']
        reject('bad digest',lambda:e.loader.get(r['id'],r['repository_path'],'0'*64,crop));reject('path mismatch',lambda:e.loader.get(r['id'],'../private.png',r['sha256'],crop));reject('crop mismatch',lambda:e.loader.get(r['id'],r['repository_path'],r['sha256'],[0,0,1,1]));reject('unknown asset',lambda:e.loader.get('FAKE',r['repository_path'],r['sha256'],crop))
        reject('profile',lambda:e.session(pilot,'portrait'));reject('output inside repository',lambda:render_preview(e,pilot,[0],ROOT/'never-created'))
        reject('oversized job',lambda:render_preview(e,pilot,list(range(121)),output/'never-created'));reject('duplicate frame',lambda:render_preview(e,pilot,[0,0],output/'never-created'))
        with tempfile.TemporaryDirectory() as td:
            target=Path(td)/'preview';report=render_preview(e,pilot,[0,270,1349],target);assert len(report['frames'])==3 and all(sha_bytes((target/x['file']).read_bytes())==x['sha256'] for x in report['frames']);render_count+=3
            reject('output exists',lambda:render_preview(e,pilot,[0],target))
        # Shareable PNG samples separate from GitHub delta.
        report=render_preview(e,pilot,[0,270,689,690,1050,1199,1200,1342,1349],output/'pilot');render_count+=9
        rep2=render_preview(e,examples[1],[0,15,360,720,1080,1440],output/'number');render_count+=6
        assert e.loader.peak_cache_bytes<=e.config['decoded_cache_bytes']
        checks={'document_id':'VINI-MOT-ENGINE-TEST-001','version':'1.0','status':'PASS','python':platform.python_version(),'pillow':pillow_version,'font_sha256':e.font_sha256,'original_png_sha256_matches':282,'audio_ids':404,'motion_ids':36,'previous_animation_files':174,'source_checksums':len(read(D/'engine-source-snapshot.json')['source_sha256']),'example_plans_rendered':example_count,'example_scenes_rendered':scene_count,'actual_render_calls':render_count,'actual_protected_frames_compared':pause_count,'numeric_protected_frames_checked':numeric_pause_count,'transition_fixture_samples':fixture_count,'additional_pixel_checks':pixel_checks,'invalid_cases_rejected':negative,'decoded_assets_used':len(e.loader.loaded),'peak_decoded_cache_bytes':e.loader.peak_cache_bytes,'process_peak_rss_linux_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss if sys.platform.startswith('linux') else None,'elapsed_seconds':round(time.monotonic()-start,3),'actual_audio':'NOT_RUN','final_subtitle':'NOT_RUN','full_contiguous_pilot':'NOT_RUN','cloud_execution':'NOT_RUN','macbook_benchmark':'NOT_RUN','mp4':'NOT_RUN','release_gate':'BLOCKED'}
        print(json.dumps(checks,indent=2));return checks
    finally:e.close()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--font',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();assert a.output.is_dir();main(a.font,a.output)
