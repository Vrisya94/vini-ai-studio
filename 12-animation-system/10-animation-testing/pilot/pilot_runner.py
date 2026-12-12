"""STEP14 bounded silent draft pilot. Outputs outside source repository."""
import argparse, hashlib, io, json, sys, time, resource
from pathlib import Path
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
def digest(b): return hashlib.sha256(b).hexdigest()
def load(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def put(p,d): Path(p).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def require(ok,msg):
    if not ok: raise ValueError(msg)
def init(root,font):
    root=Path(root).resolve(); a=root/'12-animation-system'
    sys.path.insert(0,str(a/'09-animation-engine'));sys.path.insert(0,str(a/'10-animation-testing/qc'))
    from frame_renderer import Engine
    from qc_frame_renderer import QCSession
    snapshot=load(HERE/'pilot-source-snapshot.json')
    for p,h in snapshot['source_sha256'].items():
        f=(root/p).resolve();require(f.is_relative_to(root) and f.is_file() and digest(f.read_bytes())==h,'source drift '+p)
    for x in load(root/'10-asset-index/master-asset-index.json')['assets']:
        f=(root/x['repository_path']).resolve();require(f.is_relative_to(root) and digest(f.read_bytes())==x['sha256'],'PNG drift '+x['id'])
    e=Engine(root,font); q=QCSession(e,e.adapter.pilot(),'lite');require(q.total==1350 and q.size==(960,540),'pilot contract');return e,q

def visual_key(s):
    return digest(json.dumps({k:s[k] for k in ('world','screen','camera','transition')},sort_keys=True,separators=(',',':')).encode())
def run_batch(q,out,batch):
    from quality_validators import frame_integrity,visual_state,continuity,pause_signature
    start,end=batch['start_frame'],batch['end_frame_exclusive'];require(type(start)==type(end)==int and 0<=start<end<=1350 and end-start<=120,'batch bounds')
    records=[];prev=None;last_key=None;last_png=None;last_pix=None;last_text=None;last_f=None;calls=0;t0=time.monotonic()
    for f in range(start,end):
        s=q.state(f);margin,n=visual_state(s);key=visual_key(s)
        if prev is not None: continuity(prev,s)
        if s['protected_pause']:pause_signature(s)
        if key!=last_key:
            im,meta=q.render(f)
            with im:
                buf=io.BytesIO();im.save(buf,format='PNG',compress_level=1);last_png=buf.getvalue();last_pix=digest(im.tobytes())
            last_key=key;last_text=meta['text_layout'];last_f=f;calls+=1
        p=out/f'frame-{f:06d}.png';require(not p.exists(),'output exists');p.write_bytes(last_png)
        png=p.read_bytes();h=digest(png);require(frame_integrity(png,q.size,h)==last_pix,'PNG roundtrip')
        records.append({'frame':f,'scene_id':s['scene_id'],'filename':p.name,'sha256':h,'pixel_sha256':last_pix,'bytes':len(png),'render_source_frame':last_f,'visual_state_sha256':key,'protected_pause':s['protected_pause'],'foreground_count':n,'safe_margin':margin,'text_layout':last_text,'audio_enabled':False})
        prev=s
    return {'batch_id':batch['batch_id'],'start_frame':start,'end_frame_exclusive':end,'frame_count':len(records),'render_calls':calls,'reused_frames':len(records)-calls,'wall_seconds':round(time.monotonic()-t0,3),'records':records}

def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT);p.add_argument('--font',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--batch',type=int);a=p.parse_args();out=a.output.resolve();root=a.root.resolve();require(not out.is_relative_to(root),'output must be outside source repo');out.mkdir(parents=True,exist_ok=True);plan=load(HERE/'final-pilot-render-plan.json');e,q=init(root,a.font);t0=time.monotonic();reports=[]
    try:
        selected=plan['batches'] if a.batch is None else [x for x in plan['batches'] if x['batch_id']==a.batch];require(bool(selected),'unknown batch')
        for b in selected:
            rep=run_batch(q,out,b);put(out/f'batch-{b["batch_id"]:02d}.json',rep);reports.append(rep);print('batch',b['batch_id'],rep['frame_count'],rep['render_calls'],rep['wall_seconds'],flush=True)
        put(out/('run-summary.json' if a.batch is None else f'run-summary-{a.batch:02d}.json'),{'render_calls':sum(r['render_calls'] for r in reports),'reused_frames':sum(r['reused_frames'] for r in reports),'frame_count':sum(r['frame_count'] for r in reports),'font_sha256':e.font_sha256,'cache_peak_bytes':e.loader.peak_cache_bytes,'loaded_assets':sorted(e.loader.loaded),'wall_seconds':round(time.monotonic()-t0,3),'peak_rss_platform_units':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'platform':sys.platform,'release_gate':'BLOCKED'})
    finally:e.close()
if __name__=='__main__':main()
