#!/usr/bin/env python3
"""Offline CLI for an already authorized repository snapshot. Small silent PNG previews only."""
import argparse,hashlib,json,sys,time,platform
from pathlib import Path
sys.dont_write_bytecode=True
from PIL import __version__ as pillow_version
from frame_renderer import Engine
from asset_loader import need,read,sha_bytes
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
def render_preview(engine,plan,frames,out,profile=None):
    need(isinstance(frames,list) and 1<=len(frames)<=120 and all(type(f) is int for f in frames) and len(set(frames))==len(frames),'frame job limit or duplicate')
    s=engine.session(plan,profile);need(all(0<=f<s.total for f in frames),'frame outside project');out=Path(out).resolve();need(not out.is_relative_to(engine.root),'output must be outside repository');need(not out.exists() and out.parent.is_dir(),'new output directory required');out.mkdir();records=[];t=time.monotonic()
    try:
        for f in frames:
            im,meta=s.render(f);name=f'frame-{f:06d}.png';p=out/name
            try:
                with p.open('xb') as handle:im.save(handle,format='PNG',compress_level=3)
                meta.update(file=name,sha256=sha_bytes(p.read_bytes()),bytes=p.stat().st_size,size_px=list(im.size),pixel_sha256=sha_bytes(im.tobytes()));records.append(meta)
            finally:im.close()
        report={'document_id':'VINI-MOT-PREVIEW-REPORT-001','version':'1.0','status':'Draft PNG preview','profile':s.profile,'plan_schema':plan['document_id'],'project_total_frames':s.total,'rendered_frames':len(records),'size_px':list(s.size),'frames':records,'font_sha256':engine.font_sha256,'python':platform.python_version(),'pillow':pillow_version,'elapsed_seconds':round(time.monotonic()-t,3),'peak_decoded_cache_bytes':engine.loader.peak_cache_bytes,'actual_audio_enabled':False,'subtitle_enabled':False,'mp4_rendered':False,'cloud_execution':False,'release_gate':'BLOCKED'}
        with (out/'preview-report.json').open('x',encoding='utf8') as f:json.dump(report,f,ensure_ascii=False,indent=2)
        return report
    except Exception:
        (out/'INCOMPLETE.txt').write_text('Preview failed. Partial output is not approved.\n');raise
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--pilot',action='store_true');g.add_argument('--plan',type=Path);p.add_argument('--example',type=int,help='0–7, only with --plan example-production-plans.json');p.add_argument('--frames',type=int,nargs='+',required=True);p.add_argument('--profile',choices=['lite','standard','full_hd']);p.add_argument('--font',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();e=Engine(ROOT,a.font)
    try:
        if a.pilot:need(a.example is None,'example requires plan');plan=e.adapter.pilot()
        else:
            plan=read(a.plan)
            if isinstance(plan,list):need(a.example is not None and 0<=a.example<len(plan),'choose example index');plan=plan[a.example]
            else:need(a.example is None,'not an example collection')
        print(json.dumps(render_preview(e,plan,a.frames,a.output,a.profile),ensure_ascii=False,indent=2))
    finally:e.close()
