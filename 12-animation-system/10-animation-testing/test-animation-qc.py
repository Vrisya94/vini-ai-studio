#!/usr/bin/env python3
"""STEP13 numeric and sampled raster quality checks; silent draft only."""
import argparse,copy,io,json,sys,time,platform,resource
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2];A=ROOT/'12-animation-system';sys.path[:0]=[str(A/'09-animation-engine'),str(A/'10-animation-testing/qc')]
from PIL import Image,__version__ as pillow_version
from asset_loader import read,need,sha_bytes,safe_path
from qc_frame_renderer import Engine,QCSession
from educational_content_panel import enabled
from quality_validators import *
from transition_processor import composite

def main(font,out):
    out=Path(out).resolve();need(not out.is_relative_to(ROOT) and not out.exists() and out.parent.is_dir(),'new external output required');out.mkdir();e=Engine(ROOT,font);start=time.monotonic();rep={'document_id':'VINI-MOT-QC-REPORT-001','version':'1.0','status':'DRAFT_QC','release_gate':'BLOCKED','checks':[],'number_contrast':[],'frames':[],'invalid_cases_rejected':[]};m={k:0 for k in ['numeric_frames','adjacent_same_scene_pairs','foreground_samples','foreground_bbox_overlap_pairs','protected_numeric_frames','protected_pixel_samples','render_calls','text_layout_records','transition_fixture_samples']};m['minimum_safe_margin']=1
    def check(id,details,status='PASS'):rep['checks'].append(dict(id=id,details=details,status=status))
    def reject(name,fn):
        try:fn()
        except (ValueError,AssertionError,KeyError,OSError,TypeError):rep['invalid_cases_rejected'].append(name);return
        raise AssertionError('accepted invalid: '+name)
    def render(q,f,tag,panel=True,save=False):
        im,meta=q.render(f,panel);m['render_calls']+=1
        with im:
            buf=io.BytesIO();im.save(buf,format='PNG',compress_level=3);data=buf.getvalue();h=sha_bytes(data);pix=frame_integrity(data,q.size,h);need(pix==sha_bytes(im.tobytes()),'pixel roundtrip');need(meta['actual_audio_enabled'] is False and meta['release_gate']=='BLOCKED','release guard')
            for t in meta['text_layout']:need(t['font_px']>=max(12,round(q.size[1]*.022)),'font minimum');m['text_layout_records']+=1
            row=dict(project=tag,frame=f,size_px=list(q.size),sha256=h,pixel_sha256=pix,bytes=len(data),panel=meta['panel'] is not None)
            if save:path=out/f'{tag}-{f:06d}.png';path.write_bytes(data);row['file']=path.name
            rep['frames'].append(row);return pix
    try:
        snap=read(A/'10-animation-testing/qc/qc-source-snapshot.json');need(len(snap['source_sha256'])==195,'snapshot count')
        for p,h in snap['source_sha256'].items():need(sha_bytes(safe_path(ROOT,p).read_bytes())==h,'source drift '+p)
        for r in e.loader.assets.values():need(sha_bytes(safe_path(ROOT,r['repository_path']).read_bytes())==r['sha256'],'asset drift')
        check('AQC-01','192 previous animation files, 3 source documents, 282 PNG checksums')
        plans=[e.adapter.pilot()]+read(A/'08-animation-templates/example-production-plans.json')
        for i,p in enumerate(plans):
            q=QCSession(e,p);tag='pilot' if i==0 else f'example-{i:02d}';prev=None;pause_ref=None;groups=[];starts=[]
            for f in range(q.total):
                s=q.state(f);margin,n=visual_state(s,enabled(q.base));m['minimum_safe_margin']=min(m['minimum_safe_margin'],margin);m['foreground_samples']+=n;m['numeric_frames']+=1
                fg=[projected(t,s['camera']) for t in s['world'] if t['z']>0 and t['transform']['opacity']>0];m['foreground_bbox_overlap_pairs']+=sum(overlap(x,y) for j,x in enumerate(fg) for y in fg[j+1:])
                if prev is None or prev['scene_id']!=s['scene_id']:starts.append(f)
                else:continuity(prev,s);m['adjacent_same_scene_pairs']+=1
                if s['protected_pause']:
                    sig=pause_signature(s);m['protected_numeric_frames']+=1
                    if pause_ref is None:pause_ref=sig;groups.append([f,f])
                    else:need(sig==pause_ref,'pause state drift');groups[-1][1]=f
                else:pause_ref=None
                prev=s
            for a,b in groups:
                hs=[render(q,f,tag) for f in [a,(a+b)//2,b]];need(len(set(hs))==1,'pause pixels drift');m['protected_pixel_samples']+=3
            for f in starts:render(q,f,tag)
            if i==0:
                for f in [269,270,271,689,690,1050,1199,1200,1335,1342,1349]:render(q,f,tag,save=f in (270,690,1050,1200,1349))
                im,_=q.render(1349);m['render_calls']+=1;need(im.getextrema()==((255,255),(244,244),(224,224)),'last cream');im.close()
                for f in [270,690,1050,1349]:
                    im,_=q.base.render(f);m['render_calls']+=1;h=sha_bytes(im.tobytes());im.close();need(h==render(q,f,tag),'non-number regression')
            if i==2:
                for sc in p['scenes']:
                    f=sc['start_frame']+15;before=number_contrast(q,f,False);after=number_contrast(q,f,True);need(before['eligible_pixels']==after['eligible_pixels'],'metric mask mismatch');rep['number_contrast'].append(dict(before=before,after=after));render(q,f,'number-before',False,True);render(q,f,'number-after',True,True)
                for profile in ['standard','full_hd']:render(QCSession(e,p,profile),15,'number-'+profile)
            print('completed',tag,flush=True)
        check('AQC-02','All numeric frames: safe area, screen separation, background coverage; foreground overlaps counted separately')
        check('AQC-03','Adjacent same-scene numeric motion continuity; planned reveal at frame 690 exempt')
        check('AQC-04','All protected states equal within each interval; three pixel samples per interval')
        lib=e.adapter.lib['lib'];kf=e.adapter.lib['kf'];size=(97,55)
        with Image.new('RGB',size,(20,60,100)) as x,Image.new('RGB',size,(200,140,80)) as y:
            for mid,(rec,pr) in lib[0].items():
                if rec['category']!='transition':continue
                for f in range(pr['duration_frames']+1):
                    eff=kf.resolve(lib,mid,f)['value']
                    with composite(eff,{'A':x,'B':y},size) as im:
                        if eff['weights'] is not None:
                            vals={'A':(20,60,100),'B':(200,140,80),'color':(255,244,224)};expected=[sum(vals[k][j]*v for k,v in eff['weights'].items()) for j in range(3)];need(all(abs(a-b)<=1 for a,b in zip(im.getpixel((48,27)),expected)),'blend sample')
                        else:
                            for k,_,clip in eff['rectangles']:
                                a,b=round(clip[0]*97),round(clip[2]*97);need(all(im.getpixel((j,27))==(x if k=='A' else y).getpixel((0,0)) for j in range(a,b)),'partition sample')
                        m['transition_fixture_samples']+=1
        check('AQC-05','Synthetic transition raster samples and actual final cream frame')
        check('AQC-06','Sample PNG encode, verify, decode, pixel hash and minimum text font')
        ratio=contrast((36,70,58),(255,244,224));need(ratio>=4.5,'text palette contrast');check('AQC-07',f'Screen text palette contrast {ratio:.2f}:1; not full glyph review')
        improved=all(x['after']['p10_ratio']>x['before']['p10_ratio'] and x['after']['fraction_at_least_4_5']>=.95 for x in rep['number_contrast']);check('AQC-08','Five dark-core contrast samples at pulse peak; >=95% pixels at ratio >=4.5 and p10 improves; proxy only','PASS' if improved else 'REVIEW')
        need(e.loader.peak_cache_bytes<=e.config['decoded_cache_bytes'],'cache budget');check('AQC-09','Decoded cache within 64 MiB')
        q=QCSession(e,plans[0]);reject('frame 1350',lambda:q.render(1350));reject('negative frame',lambda:q.render(-1));reject('fractional frame',lambda:q.render(1.5));bad=copy.deepcopy(plans[0]);bad['audio_enabled']=True;reject('audio activation',lambda:QCSession(e,bad));reject('invalid PNG',lambda:frame_integrity(b'bad',(960,540)));reject('wrong size',lambda:frame_integrity((out/'pilot-000270.png').read_bytes(),(1,1)));reject('wrong hash',lambda:frame_integrity((out/'pilot-000270.png').read_bytes(),(960,540),'0'*64));badstate=copy.deepcopy(q.state(270));badstate['camera']['zoom']=2;reject('unsafe zoom',lambda:visual_state(badstate));badstate=copy.deepcopy(q.state(1050));badstate['planned_audio_cue_ids']=['fake'];reject('pause audio intrusion',lambda:pause_signature(badstate));badstate=copy.deepcopy(q.state(271));badstate['camera']['zoom']=1.12;reject('camera jump',lambda:continuity(q.state(270),badstate));check('AQC-10','Invalid inputs rejected')
        check('AQC-11','Human visual review, font rights, educational review and final subtitle pending','REVIEW');check('AQC-12','Full contiguous pixel render, actual audio/mix/silence, external cloud, MP4 and MacBook benchmark not run','NOT_RUN');check('AQC-13','Independent rights, visual and audio QC required','BLOCKED')
        m.update(png_roundtrip_records=len(rep['frames']),peak_decoded_cache_bytes=e.loader.peak_cache_bytes,process_peak_rss_linux_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss if sys.platform.startswith('linux') else None,elapsed_seconds=round(time.monotonic()-start,3),python=platform.python_version(),pillow=pillow_version,font_sha256=e.font_sha256,original_png=282,previous_animation_files=192,source_checksums=195,audio_ids=len(e.adapter.lib['audio']),motion_ids=len(e.adapter.lib['motion']));rep['metrics']=m
        (out/'animation-qc-report.json').write_text(json.dumps(rep,indent=2)+'\n');print(json.dumps(dict(metrics=m,number_contrast=rep['number_contrast'],checks=rep['checks']),indent=2))
    finally:e.close()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--font',required=True);p.add_argument('--output',required=True);a=p.parse_args();main(a.font,a.output)
