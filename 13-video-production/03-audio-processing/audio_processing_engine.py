"""STEP 4: fixture-only processing. Reuses STEP 3 import preflight, never grants rights."""
from pathlib import Path
import json,sys,re,math,shutil,tempfile,hashlib,os
from pcm_sample_processor import CFG,require,decode,trim,channel_convert,resample,adjust_level,write_pcm24
from waveform_analyzer import analyze
HERE=Path(__file__).resolve().parent
def load(p):return json.loads(Path(p).read_text())
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def baseline(repo):
    r=Path(repo).resolve(); snap=load(HERE/'audio-processing-source-snapshot.json')
    for name,digest in (snap['previous_video_production_files']|snap['v4_sources']).items():
        p=r/name; require(p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(r) and sha(p)==digest,'source mismatch: '+name)
    # Use exact pinned STEP 3 implementation, not a previously imported module from elsewhere.
    imp=r/'13-video-production/02-audio-import';sys.path.insert(0,str(imp))
    import audio_import_manager as manager
    import audio_file_validator as validator
    require(Path(manager.__file__).resolve()==imp/'audio_import_manager.py' and Path(validator.__file__).resolve()==imp/'audio_file_validator.py','wrong STEP3 module path')
    return r,manager,validator

def validate_job(j,manager):
    keys={'job_id','import_request','trim_source_samples','target_channels','gain_mode','target_peak_dbfs','budget_samples','release_gate'}
    require(type(j) is dict and set(j)==keys,'job fields invalid'); require(isinstance(j['job_id'],str) and re.fullmatch(r'PROC-FIX-[A-Z0-9-]{1,48}',j['job_id']),'invalid job ID')
    r=j['import_request'];manager.validate_request(r);require(r['mode']=='fixture' and r['variant']=='source' and j['release_gate']=='BLOCKED','fixture source only')
    b=j['trim_source_samples'];require(b is None or type(b) is list and len(b)==2 and all(type(v) is int and v>=0 for v in b) and b[0]<b[1],'invalid trim')
    require(type(j['target_channels']) is int and j['target_channels'] in (1,2),'invalid target channels')
    require(j['gain_mode'] in ('reduce_only','normalize_peak') and type(j['target_peak_dbfs']) in (int,float) and math.isfinite(j['target_peak_dbfs']) and -30<=j['target_peak_dbfs']<=-3,'invalid gain/peak')
    b=j['budget_samples'];require(b is None or type(b) is int and 1<=b<=1440000,'invalid budget')

def process(repo,workspace,source,job):
    r,m,v=baseline(repo);validate_job(job,m);require(CFG['mode']=='fixture_only' and all(CFG[k] is False for k in ('production_audio_enabled','external_cloud_enabled','publication_enabled')),'processing gates changed')
    p=Path(source);w=Path(workspace);require(w.is_dir() and not w.is_symlink() and p.is_file() and not p.is_symlink(),'private regular source/workspace required');w=w.resolve();p=p.resolve()
    require(not w.is_relative_to(r) and not r.is_relative_to(w) and not p.is_relative_to(r) and not p.is_relative_to(w),'source and workspace must be disjoint from repository and each other')
    require(shutil.disk_usage(w).free>=CFG['min_free_disk_bytes']+128*1024**2,'insufficient free disk')
    dest=w/job['job_id'];dest.mkdir(mode=0o700) # exclusive job ownership; no overwrite
    try:
        request=job['import_request'];m.verify_source(p,request)
        # Snapshot exact source bytes privately; verify before decoding, no source mutation.
        with tempfile.TemporaryDirectory(prefix='source-',dir=dest) as tmp:
            source_copy=Path(tmp)/('source'+p.suffix.lower());shutil.copyfile(p,source_copy);source_copy.chmod(0o600);m.verify_source(source_copy,request)
            overlay=load(r/'13-video-production/02-audio-import/rights-consent-overlay.json')
            intake=m.preflight(r,source_copy,request,overlay,territory='fixture-only',platform='private-review',as_of='2026-12-12');ins=intake['inspection']
            require(intake['status']=='FIXTURE_ONLY' and not ins['silent'] and not ins['full_scale_samples'],'silent or full-scale source requires review')
            x=decode(source_copy,ins);before=analyze(x,ins['sample_rate']); y,trim_report=trim(x,job['trim_source_samples']);y,ch_report=channel_convert(y,job['target_channels']);y,resample_report=resample(y,ins['sample_rate'])
            budget=job['budget_samples'];require(budget is None or len(y)<=budget,'master exceeds budget; no automatic duration change')
            y,gain_report=adjust_level(y,job['gain_mode'],job['target_peak_dbfs']);after=analyze(y,48000);out=dest/'fixture-master.wav';writer=write_pcm24(out,y);out.chmod(0o600);master=v.inspect(out)
            require(master['format']=='WAV' and master['codec']=='pcm_s24le' and master['channels']==job['target_channels'] and master['sample_rate']==48000 and master['bit_depth']==24 and master['decoded_sample_frames']==len(y) and not master['silent'] and not master['full_scale_samples'] and master['sample_peak_dbfs']<=-3+1e-6,'master QC failed')
            m.verify_source(source_copy,request);m.verify_source(p,request)
            lineage={'record_type':'FIXTURE_LINEAGE_ONLY','audio_id':request['audio_id'],'version':request['version'],'parent_sha256':request['expected_sha256'],'child_sha256':master['sha256'],'operations':['explicit_boundary_trim','channel_conversion','sample_rate_conversion','peak_level_adjustment','pcm24_write'],'rights_id':None,'production_derivative_registered':False,'release_gate':'BLOCKED'}
            report={'document_id':'VINI-VID-AUDPROC-JOB-001','status':'FIXTURE_TECHNICAL_PASS','job':job,'source':ins,'before':before,'trim':trim_report,'channel':ch_report,'resample':resample_report,'gain':gain_report,'after_prequantization':after,'writer':writer,'master':master,'lineage':lineage,'approval_status':'Pending','audio_enabled':False,'production_audio_enabled':False,'release_gate':'BLOCKED'}
            with (dest/'processing-report.json').open('x') as f:json.dump(report,f,indent=2,allow_nan=False);f.write('\n')
            (dest/'processing-report.json').chmod(0o600)
        return report
    except Exception:
        shutil.rmtree(dest);raise
if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('repo');ap.add_argument('workspace');ap.add_argument('source');ap.add_argument('job_json');a=ap.parse_args();print(json.dumps(process(a.repo,a.workspace,a.source,load(a.job_json)),indent=2,allow_nan=False))
