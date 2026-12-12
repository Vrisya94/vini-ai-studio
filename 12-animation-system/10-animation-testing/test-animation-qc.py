#!/usr/bin/env python3
"""Offline QC of original asset snapshots and sampled PNGs. No release authorization."""
import argparse,copy,json,sys,time,platform,resource
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2];D=ROOT/'12-animation-system/09-animation-engine';sys.path.insert(0,str(D))
from PIL import Image,ImageDraw,ImageFont,__version__ as pillow_version
import numpy as np
from asset_loader import read,need,sha_bytes,safe_path
from frame_renderer import Engine
from qc_renderer import QCSession,verify_snapshot,panel_box
from animation_qc import frame_integrity,number_contrast,inspect_state,text_qc,release_gate
from transition_processor import composite

def run(font,out):
    out=Path(out).resolve();need(not out.is_relative_to(ROOT) and not out.exists() and out.parent.is_dir(),'fresh external output dir required');out.mkdir();start=time.monotonic();e=Engine(ROOT,font);calls=0;numeric=0;fg=0;pause=0;pixpause=0;mx=0.;zoomstep=0.;ratios=[];contrast_rows=[];neg=[];same=0;frame_checks=0;fixture_count=0;scene_count=0;files=[]
    def reject(name,fn):
        try:fn()
        except (ValueError,OSError,KeyError,TypeError):neg.append(name);return
        raise AssertionError('accepted '+name)
    def render(s,f):
        nonlocal calls
        im,m=s.render(f);calls+=1;assert im.mode=='RGB' and im.size==s.size and m['release_gate']=='BLOCKED' and m['actual_audio_enabled'] is False;ratios.append(text_qc(m,im.size));return im,m
    def export(im,name):
        nonlocal frame_checks
        p=out/name;im.save(p,format='PNG',compress_level=3);record={'file':name,'size_px':list(im.size),'sha256':sha_bytes(p.read_bytes()),'pixel_sha256':sha_bytes(im.tobytes()),'bytes':p.stat().st_size};assert frame_integrity(p,im.size,record['sha256'],record['pixel_sha256']);frame_checks+=1;files.append(record)
    try:
        source_count=verify_snapshot(ROOT)
        for r in e.loader.assets.values():assert sha_bytes(safe_path(ROOT,r['repository_path']).read_bytes())==r['sha256']
        assert len(e.adapter.lib['audio'])==404 and len(e.adapter.lib['motion'])==36
        pilot=e.adapter.pilot();examples=read(ROOT/'12-animation-system/08-animation-templates/example-production-plans.json');assert len(examples)==8
        for plan in [pilot]+examples:
            q=QCSession(e,plan);prev=None;pauses=[];pause_start=None
            for f in range(q.total):
                st=q.state(f);x=inspect_state(st,prev);numeric+=1;fg+=x['visible_foreground'];mx=max(mx,x['max_corner_step_px']);zoomstep=max(zoomstep,x['zoom_step']);pause+=int(x['protected']);
                if q.enabled:panel_box(st,q.panel,q.size)
                if x['protected'] and pause_start is None:pause_start=f
                if not x['protected'] and pause_start is not None:pauses.append((pause_start,f));pause_start=None
                prev=st
            if pause_start is not None:pauses.append((pause_start,q.total))
            for a,b in pauses:
                hashes=[]
                for f in [a,a+30,a+75,a+120,b-1]:
                    im,m=render(q,f);hashes.append(sha_bytes(im.tobytes()));im.close();pixpause+=1
                assert len(set(hashes))==1
            scenes=([0,150,360,660,960,1200] if q.kind=='pilot' else [s['start_frame'] for s in plan['scenes']]);scene_count+=len(scenes)
            for f in scenes:
                im,m=render(q,f)
                if not q.enabled:
                    orig,_=render(q.base,f);assert im.tobytes()==orig.tobytes();same+=1;orig.close()
                im.close()
        q=QCSession(e,pilot);im,m=render(q,1349);assert im.getextrema()==((255,255),(244,244),(224,224));export(im,'pilot-final.png');im.close()
        number=examples[1];q=QCSession(e,number);pairs=[]
        for sc in number['scenes']:
            a=sc['start_frame'];asset=next(t['asset_id'] for t in sc['tracks'] if t['kind']=='object')
            for f in (a,a+15,sc['end_frame_exclusive']-1):
                row=number_contrast(q,f);row['profile']='lite';assert row['after_p10']>=4.5 and row['after_p10']>row['before_p10'];contrast_rows.append(row)
            old,_=render(q.base,a+15);new,m=render(q,a+15);assert old.tobytes()!=new.tobytes();x,y,r,b=m['content_panel']['box_px'];diff=np.any(np.asarray(old)!=np.asarray(new),axis=2);diff[y:b,x:r]=False;assert not diff.any(),'pixels outside panel changed';export(old,asset+'-before.png');export(new,asset+'-after.png');pairs.append((old.resize((480,270)),new.resize((480,270))));old.close();new.close()
        for profile in ('standard','full_hd'):
            q=QCSession(e,number,profile);row=number_contrast(q,15);row['profile']=profile;assert row['after_p10']>=4.5 and row['after_p10']>row['before_p10'];contrast_rows.append(row);im,m=render(q,15);export(im,'number-'+profile+'.png');im.close()
        size=(97,55);A=Image.new('RGB',size,(20,60,100));B=Image.new('RGB',size,(200,140,80));lib=e.adapter.lib['lib'];kf=e.adapter.lib['kf']
        for mid,(rec,pr) in lib[0].items():
            if rec['category']!='transition':continue
            for f in range(pr['duration_frames']+1):
                eff=kf.resolve(lib,mid,f)['value'];im=composite(eff,{'A':A,'B':B},size);fixture_count+=1;assert im.size==size and im.mode=='RGB'
                if eff['weights'] is not None:
                    vals={'A':(20,60,100),'B':(200,140,80),'color':(255,244,224)};exp=[sum(vals[k][i]*v for k,v in eff['weights'].items()) for i in range(3)];assert all(abs(x-y)<=1 for x,y in zip(im.getpixel((0,0)),exp)) and im.getpixel((0,0))==im.getpixel((96,54))
                else:
                    for k,_,clip in eff['rectangles']:
                        a,b=round(clip[0]*size[0]),round(clip[2]*size[0]);expected=A.getpixel((0,0)) if k=='A' else B.getpixel((0,0));assert all(im.getpixel((x,27))==expected for x in range(a,b))
                im.close()
        A.close();B.close()
        r=files[1];p=out/r['file'];reject('wrong PNG SHA',lambda:frame_integrity(p,r['size_px'],'0'*64,r['pixel_sha256']));reject('wrong pixel SHA',lambda:frame_integrity(p,r['size_px'],r['sha256'],'0'*64));reject('wrong dimensions',lambda:frame_integrity(p,[1,1],r['sha256'],r['pixel_sha256']));bad=out/'bad-fixture.png';bad.write_bytes(b'not a PNG');reject('invalid PNG bytes',lambda:frame_integrity(bad,[1,1],sha_bytes(bad.read_bytes()),'0'*64));bad.unlink()
        st=QCSession(e,pilot).state(1050)
        for name,change in [('pause audio cue',lambda z:z.update(planned_audio_cue_ids=['FAKE'])),('release',lambda z:z.update(release_gate='CLEARED')),('camera zoom',lambda z:z['camera'].update(zoom=1.5)),('camera coverage',lambda z:z['camera'].update(center_xy=[.1,.5])),('safe area',lambda z:z['world'][1]['transform'].update(translate_xy=[2,0])),('pause opacity',lambda z:z['world'][1]['transform'].update(opacity=.5))]:
            z=copy.deepcopy(st);change(z);reject(name,lambda z=z:inspect_state(z))
        q=QCSession(e,number);st=q.state(15);z=copy.deepcopy(st);next(l for l in z['world'] if l['z']==20)['transform']['translate_xy']=[.3,0];reject('panel overflow',lambda:panel_box(z,q.panel,q.size));reject('frame out of range',lambda:q.render(q.total));z=copy.deepcopy(number);z['audio_enabled']=True;reject('unauthorized audio',lambda:QCSession(e,z));reject('bad text layout',lambda:text_qc({'text_layout':[{'font_px':1,'lines':1,'slot_px':[0,0,100,100]}]},(960,540)))
        sheet=Image.new('RGB',(1000,5*290+85),'#F5F2EA');d=ImageDraw.Draw(sheet);font1=ImageFont.truetype(str(font),24);font2=ImageFont.truetype(str(font),16);d.text((20,14),'NUMBER LEARNING  |  STEP 12 vs STEP 13',font=font1,fill='#24463A');d.text((20,49),'Before: original engine',font=font2,fill='#24463A');d.text((510,49),'After: cream content panel',font=font2,fill='#24463A')
        for i,(a,b) in enumerate(pairs):sheet.paste(a,(10,75+i*290));sheet.paste(b,(510,75+i*290));a.close();b.close()
        sheet.save(out/'number-comparison.jpg',quality=90);sheet.close()
        assert numeric==7110 and pause==450 and pixpause==15 and scene_count==26 and fixture_count==116
        assert e.loader.peak_cache_bytes<=67108864;assert verify_snapshot(ROOT)==source_count
        return {'document_id':'VINI-MOT-QC-REPORT-001','version':'1.0','status':'PASS_SCOPE','scope':'All planned frame geometry, sampled raster QC, number panel contrast; not full pixel sequence approval','counts':{'source_checksums':source_count,'previous_animation_files':192,'original_png':282,'audio_ids':404,'motion_ids':36,'plans':9,'scenes':scene_count,'numerical_frames':numeric,'foreground_samples':fg,'protected_numeric_frames':pause,'protected_pixel_samples':pixpause,'actual_render_calls':calls,'unchanged_non_number_scene_samples':same,'png_integrity_checks':frame_checks,'transition_fixture_samples':fixture_count,'number_contrast_samples':len(contrast_rows),'invalid_cases_rejected':len(neg)},'metrics':{'max_corner_step_design_px':mx,'max_zoom_step':zoomstep,'text_palette_contrast':min(ratios),'peak_decoded_cache_bytes':e.loader.peak_cache_bytes,'process_peak_rss_linux_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss if sys.platform.startswith('linux') else None,'elapsed_seconds':round(time.monotonic()-start,3),'font_sha256':e.font_sha256,'python':platform.python_version(),'pillow':pillow_version,'numpy':np.__version__},'number_contrast':contrast_rows,'negative_cases':neg,'comparison_pngs':files,'release':release_gate()}
    finally:e.close()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--font',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args();r=run(a.font,a.output);(a.output/'animation-qc-report.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'status':r['status'],'counts':r['counts'],'metrics':r['metrics']},indent=2))
