"""Verify all pilot frames, manifest, state continuity and protected pixels."""
import argparse,copy,io,sys
from pathlib import Path
from PIL import Image,ImageChops
from pilot_runner import init,load,put,digest,require,visual_key,HERE

def inventory(rows,actual_names):
    require(len(rows)==1350 and [r['frame'] for r in rows]==list(range(1350)),'missing, duplicate or reordered frames')
    names=[f'frame-{i:06d}.png' for i in range(1350)]
    require([r['filename'] for r in rows]==names and set(actual_names)==set(names),'filename inventory')
    require(all(r['audio_enabled'] is False for r in rows),'audio guard')
    for r in rows:
        i=r['render_source_frame'];require(type(i) is int and 0<=i<=r['frame'] and i//120==r['frame']//120,'reuse source')
        require(rows[i]['visual_state_sha256']==r['visual_state_sha256'] and rows[i]['pixel_sha256']==r['pixel_sha256'] and rows[i]['sha256']==r['sha256'],'reuse mismatch')
    require(len({r['pixel_sha256'] for r in rows[1050:1200]})==1,'pause pixels changed')

def verify(root,font,out,report_dir):
    from time import monotonic
    t=monotonic();out=Path(out);report_dir=Path(report_dir);report_dir.mkdir(parents=True,exist_ok=True)
    plan=load(HERE/'final-pilot-render-plan.json');expected=[(i+1,s,min(s+120,1350)) for i,s in enumerate(range(0,1350,120))];require([(x['batch_id'],x['start_frame'],x['end_frame_exclusive']) for x in plan['batches']]==expected,'batch coverage')
    batches=[load(out/f'batch-{i:02d}.json') for i in range(1,13)];rows=[]
    for b,(i,s,e) in zip(batches,expected):
        require((b['batch_id'],b['start_frame'],b['end_frame_exclusive'],b['frame_count'])==(i,s,e,e-s),'batch manifest');require([r['frame'] for r in b['records']]==list(range(s,e)),'batch order');require(b['render_calls']==sum(r['render_source_frame']==r['frame'] for r in b['records']) and b['reused_frames']==e-s-b['render_calls'],'render count');rows.extend(b['records'])
    names=[p.name for p in out.glob('frame-*.png')];inventory(rows,names)
    engine,q=init(root,font)
    from quality_validators import frame_integrity,visual_state,continuity,pause_signature
    cuts={150,360,660,960,1200};same=0;changed=0;metrics=[];prev=None;prev_thumb=None;prev_row=None;pause=None;foreground=0;min_margin=1;layouts=0
    try:
        for r in rows:
            f=r['frame'];s=q.state(f);m,n=visual_state(s);foreground+=n;min_margin=min(min_margin,m)
            require(r['visual_state_sha256']==visual_key(s) and r['scene_id']==s['scene_id'] and r['protected_pause']==s['protected_pause'] and r['foreground_count']==n and abs(r['safe_margin']-m)<1e-9,'state mismatch')
            if prev is not None:continuity(prev,s)
            if s['protected_pause']:
                sig=pause_signature(s);require(pause is None or pause==sig,'pause state change');pause=sig
            data=(out/r['filename']).read_bytes();require(len(data)==r['bytes'] and frame_integrity(data,(960,540),r['sha256'])==r['pixel_sha256'],'frame integrity')
            layouts+=len(r['text_layout'])
            with Image.open(io.BytesIO(data)) as im:
                thumb=im.resize((160,90),Image.Resampling.BOX)
                if f==1349:require(im.getextrema()==((255,255),(244,244),(224,224)),'final cream')
            if prev_row is not None:
                identical=r['pixel_sha256']==prev_row['pixel_sha256'];same+=identical;changed+=not identical
                require(r['visual_state_sha256']!=prev_row['visual_state_sha256'] or identical,'same visual state different pixels')
                with ImageChops.difference(prev_thumb,thumb) as diff:
                    hist=diff.histogram();mean=sum((i%256)*v for i,v in enumerate(hist))/(160*90*3*255)
                metrics.append({'from':f-1,'to':f,'identical_full_rgb_sha256':identical,'mean_abs_rgb_delta_160x90':round(mean,8),'kind':'hard_cut' if f in cuts else 'reveal' if f==690 else 'fade' if f>=1335 else 'within_scene'})
                prev_thumb.close()
            prev_thumb=thumb;prev=s;prev_row=r
        require(same+changed==1349,'adjacent count')
        # Negative inventory tests, without modifying real PNG or source files.
        bad=[]
        def reject(label,records,files):
            try:inventory(records,files)
            except ValueError:bad.append(label);return
            raise AssertionError('accepted '+label)
        reject('missing frame',rows[:-1],names);reject('duplicate frame',rows[:-1]+[rows[-2]],names);reject('extra PNG',rows,names+['frame-001350.png']);reject('missing PNG',rows,names[:-1]);x=copy.deepcopy(rows);x[1051]['pixel_sha256']='0'*64;reject('pause pixel tamper',x,names);x=copy.deepcopy(rows);x[10]['audio_enabled']=True;reject('audio activation',x,names)
        for label,data,h in [('bad checksum',(out/rows[0]['filename']).read_bytes(),'0'*64),('truncated PNG',b'not a PNG',None)]:
            try:frame_integrity(data,(960,540),h)
            except Exception:bad.append(label)
            else:raise AssertionError('accepted '+label)
        summary={'document_id':'VINI-MOT-PILOT-SEQ-001','version':'1.0','status':'PASS','total_frames':1350,'batches':12,'render_calls':sum(b['render_calls'] for b in batches),'reused_frames':sum(b['reused_frames'] for b in batches),'total_png_bytes':sum(r['bytes'] for r in rows),'numeric_frames':1350,'foreground_samples':foreground,'minimum_safe_margin':min_margin,'adjacent_pairs':1349,'same_scene_pairs':1344,'identical_pixel_pairs':same,'changed_pixel_pairs':changed,'protected_frames':150,'protected_unique_pixel_hashes':len({r['pixel_sha256'] for r in rows[1050:1200]}),'protected_pixel_sha256':rows[1050]['pixel_sha256'],'final_cream_rgb':[255,244,224],'text_layout_records':layouts,'negative_cases_rejected':bad,'batch_summaries':[{k:v for k,v in b.items() if k!='records'} for b in batches],'completed_batch_wall_seconds':round(sum(b['wall_seconds'] for b in batches),3),'sequence_validation_wall_seconds':round(monotonic()-t,3),'font_sha256':engine.font_sha256,'audio_enabled':False,'release_gate':'BLOCKED'}
        put(report_dir/'pilot-frame-manifest.json',{'document_id':'VINI-MOT-PILOT-FRAMES-001','version':'1.0','frames':rows,'summary':summary})
        put(report_dir/'motion-continuity-report.json',{'document_id':'VINI-MOT-PILOT-CONT-001','version':'1.0','status':'PASS','summary':summary,'adjacent_pairs':metrics,'scope':'Numeric continuity and RGB hashes for all pairs. Thumbnail RGB difference is descriptive only, not optical-flow or human visual approval.'})
        return summary
    finally:
        if prev_thumb is not None:prev_thumb.close()
        engine.close()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',required=True);p.add_argument('--font',required=True);p.add_argument('--frames',required=True);p.add_argument('--reports',required=True);a=p.parse_args();print(verify(a.root,a.font,a.frames,a.reports))
