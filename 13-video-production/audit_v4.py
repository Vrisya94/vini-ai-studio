#!/usr/bin/env python3
"""Read-only baseline audit of archived VINI v4.0. Run in an authorized development runtime, not on the owner's MacBook. No network."""
import argparse, collections, hashlib, io, json, platform, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path, PurePosixPath
A='12-animation-system/'
R=A+'release-v4/'
V='10-asset-index/master-asset-index.json'
AU='05-audio/audio-asset-index.json'
M=A+'07-motion-timeline/master-motion-index.json'
T=A+'08-animation-templates/animation-template-register.json'
P=A+'10-animation-testing/pilot/'
C=A+'07-motion-timeline/audio-cue-timeline.json'

def require(ok,msg):
    if not ok: raise ValueError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def read(d,p): return json.loads(d[p])
def archive(path):
    with zipfile.ZipFile(path) as z:
        require(z.testzip() is None,'ZIP CRC '+path.name)
        out={}; roots=set()
        for i in z.infolist():
            if i.is_dir(): continue
            p=PurePosixPath(i.filename)
            require(not p.is_absolute() and '..' not in p.parts and '\\' not in i.filename and len(p.parts)>1 and (i.external_attr>>16)&0o170000 != 0o120000,'unsafe ZIP member')
            roots.add(p.parts[0]); rel='/'.join(p.parts[1:]); require(rel not in out,'duplicate member');out[rel]=z.read(i)
        require(len(roots)==1,'ZIP root')
    return out

def check(d,p,r):
    require(p in d and len(d[p])==r['bytes'] and sha(d[p])==r['sha256'],'missing/changed '+p)

def check_manifest(d,edition):
    m=read(d,'package-manifest.json'); records=m['files']
    require(m['edition']==edition and m['version']=='4.0' and m['release_gate']=='BLOCKED','edition/release')
    require(set(d)==set(records)|{'package-manifest.json'} and m['total_files']==len(d),'manifest membership')
    for p,r in records.items():check(d,p,r)
    return len(records)

def clock(plan,cues):
    require(plan['fps']==cues['fps']==30 and cues['sample_rate']==48000 and cues['samples_per_frame']==1600,'clock')
    require(plan['total_frames']==cues['total_frames']==1350 and plan['duration_seconds']==45 and cues['total_samples']==2160000,'duration')
    require(plan['scene_boundaries_frames']==[0,150,360,660,960,1200,1350],'scene boundaries')
    require(plan['protected_pause_frames']==cues['protected_pause_frames']==[1050,1200] and cues['protected_silence_samples']==[1680000,1920000],'pause')
    end=0
    for b in plan['batches']:
        require(b['start_frame']==end and 0<b['end_frame_exclusive']-end<=120,'batch coverage');end=b['end_frame_exclusive']
    require(end==1350 and len(plan['batches'])==12,'batch end')
    require(all(plan[k] is False for k in ['audio_enabled','subtitle_enabled','cloud_enabled']) and plan['release_gate']=='BLOCKED','plan gate')
    require(len(cues['cues'])==9,'cue count')
    end=0
    for x in sorted(cues['cues'],key=lambda x:x['start_frame']):
        s,e=x['start_frame'],x['end_frame_exclusive'];require(end<=s<e<=1350,'cue overlap or range');end=e
        require(e<=1050 or s>=1200,'cue pause overlap')
        require(x['start_sample']==s*1600 and x['end_sample_exclusive']==e*1600 and x['budget_samples']==(e-s)*1600,'sample mapping')
        require(x['enabled'] is False and x['cue']['enabled'] is False and x['actual_samples'] is None and x['cue']['actual_file'] is None,'actual cue enabled')

def audit(src):
    src=Path(src); report=read(archive(src/'vini-tahap26-step15-v4.0.zip'),R+'step15-package-validation.json')
    names=['vini-ai-studio-motion-v4-full.zip','vini-ai-studio-motion-v4-lite.zip']
    full,lite=[archive(src/n) for n in names]
    packages={}
    for d,edition,n in zip((full,lite),('full-master','cloud-lite'),names):
        ref=report['distribution'][edition];require(sha((src/n).read_bytes())==ref['sha256'] and sha(d['package-manifest.json'])==ref['manifest_sha256'],'distribution archive hash')
        count=check_manifest(d,edition)
        # Re-run the existing edition verifier against a temporary extraction.
        with tempfile.TemporaryDirectory(prefix='vini-audit-') as td:
            root=Path(td)
            for p,b in d.items():q=root/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
            result=subprocess.run([sys.executable,'-B',str(root/(R+'package_verifier.py')),str(root)],capture_output=True,text=True,check=True,timeout=60)
            vr=json.loads(result.stdout);require(vr['status']=='PASS','v4 verifier')
        packages[edition]={'filename':n,'bytes':(src/n).stat().st_size,'sha256':ref['sha256'],'files':len(d),'manifest_records_verified':count,'verifier':vr}
    inv=read(full,R+'source-inventory-v4.json'); repo={}; archives=[]
    for ar in inv['source_archives']:
        path=src/ar['filename'];require(sha(path.read_bytes())==ar['sha256'],'historical archive hash '+path.name);d=archive(path);require(len(d)==ar['file_count'] and not set(repo)&set(d),'historical archive membership');repo.update(d);archives.append(ar)
    require(len(repo)==664,'historical source count')
    for x in inv['files']:check(repo,x['source_path'],x);check(full,x['preserved_path'],x)
    delta=archive(src/'vini-tahap26-step15-v4.0.zip');require(len(delta)==15 and not set(repo)&set(delta),'delta collision');repo.update(delta)
    require(len(repo)==679 and sum(p.startswith(A) for p in repo)==237,'repository archive reconstruction')
    for p,b in delta.items():
        if p in full:require(full[p]==b,'shared release mismatch '+p)
    direct={p[len(A):].split('/')[0] for p in repo if p.startswith(A)};require(len(direct)==33,'direct items')
    visual=read(full,V)['assets'];audio=read(full,AU)['records'];motion=read(full,M)['records'];tpl=read(full,T)['records']
    from PIL import Image, __version__ as pillow
    for x in visual:
        p=x['repository_path'];check(full,p,x);require(p not in lite,'Lite PNG');
        with Image.open(io.BytesIO(full[p])) as im:
            im.load();require(im.format=='PNG' and im.size==(x['width'],x['height']) and im.mode==x['color_mode'],'PNG decode/dim/mode '+p)
    require(len(visual)==len({x['id'] for x in visual})==282,'visual IDs')
    require(len(audio)==len({x['audio_id'] for x in audio})==404 and all(x['status']=='Planned' and not x['files'] and x['license_status']=='Pending' for x in audio),'audio baseline')
    require(not read(full,'05-audio/audio-rights-register.json')['records'],'rights baseline')
    for x in motion:require(sha(full[A+x['preset_path']])==x['sha256'],'motion hash')
    for x in tpl:require(sha(full[A+'08-animation-templates/'+x['profile_path']])==x['sha256'],'template hash')
    require(len(motion)==36 and len(tpl)==8,'motion/template count')
    plan=read(full,P+'final-pilot-render-plan.json');cues=read(full,C);clock(plan,cues)
    require(sha(full[plan['source_plan']])==plan['source_plan_sha256'],'pilot source')
    nar=[x for x in cues['cues'] if x['cue']['category']=='narration'];lookup={x['audio_id']:x for x in audio}
    require(len(nar)==6 and sum(x['budget_samples'] for x in nar)==1603200,'narration budget')
    for x in cues['cues']:
        a=lookup[x['cue']['audio_id']];require(a['category']==x['cue']['category'] and a['version']==x['cue']['version'],'cue binding')
    manifest=read(full,P+'pilot-frame-manifest.json')['frames'];require([x['frame'] for x in manifest]==list(range(1350)),'historical frame manifest order');require(len({x['pixel_sha256'] for x in manifest[1050:1200]})==1,'historical pause hash')
    prev=read(full,P+'pilot-preview-report.json')['video'];video=src/prev['filename'];require(sha(video.read_bytes())==prev['sha256'],'preview hash')
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_type,codec_name,width,height,avg_frame_rate,nb_read_frames:format=duration','-of','json',str(video)],text=True,timeout=60))
    s=probe['streams'];require(len(s)==1 and s[0]['codec_type']=='video' and s[0]['codec_name']=='vp9' and [s[0]['width'],s[0]['height']]==[960,540] and s[0]['avg_frame_rate']=='30/1' and int(s[0]['nb_read_frames'])==1350 and float(probe['format']['duration'])==45,'preview decode')
    ff=subprocess.check_output(['ffmpeg','-version'],text=True).splitlines()[0];enc=subprocess.check_output(['ffmpeg','-hide_banner','-encoders'],text=True,stderr=subprocess.STDOUT)
    runtime={'os':platform.system(),'python':platform.python_version(),'pillow':pillow,'ffmpeg':ff,'ffprobe_available':bool(shutil.which('ffprobe')),'libx264_listed':any('libx264 ' in line for line in enc.splitlines()),'aac_listed':any(' aac ' in line for line in enc.splitlines()),'encoding_test':'NOT_RUN','cloud_deployment':'NOT_RUN','macbook_runtime':'NOT_RUN'}
    # Negative checks on copies: do not modify any source archive.
    import copy
    negatives=[]
    def reject(label,fn):
        try:fn()
        except ValueError:negatives.append(label);return
        raise ValueError('invalid accepted '+label)
    bad=full.copy();bad['SKILL.md']+=b'changed';reject('changed manifest member',lambda:check_manifest(bad,'full-master'))
    bad=lite.copy();bad.pop('SKILL.md');reject('missing member',lambda:check_manifest(bad,'cloud-lite'))
    bad=lite.copy();bad['extra.txt']=b'extra';reject('extra member',lambda:check_manifest(bad,'cloud-lite'))
    for label,mut in [('wrong fps',lambda p,c:p.update(fps=25)),('wrong sample rate',lambda p,c:c.update(sample_rate=44100)),('batch gap',lambda p,c:p['batches'][1].update(start_frame=121)),('cue crosses pause',lambda p,c:c['cues'][4].update(end_frame_exclusive=1100)),('one sample mismatch',lambda p,c:c['cues'][0].update(end_sample_exclusive=220801)),('audio activation',lambda p,c:p.update(audio_enabled=True))]:
        p,c=copy.deepcopy(plan),copy.deepcopy(cues);mut(p,c);reject(label,lambda:clock(p,c))
    snapshot={'document_id':'VINI-VID-SOURCE-001','version':'1.0','scope':'Archive reconstruction; not a live GitHub checkout. v4 distribution manifests describe distributions only.','source_archives':archives,'distribution_archives':packages,'step15_delta':{'filename':'vini-tahap26-step15-v4.0.zip','sha256':sha((src/'vini-tahap26-step15-v4.0.zip').read_bytes()),'files':15},'reconstructed_files':{p:{'bytes':len(b),'sha256':sha(b)} for p,b in sorted(repo.items())},'preview':prev}
    result={'document_id':'VINI-VID-AUDIT-001','version':'1.0','status':'PASS','scope':'Fresh archive audit, PNG decode, historical frame manifest and WebM decode; no new render or audio production','packages':packages,'reconstructed_archive_files':679,'animation_files':237,'animation_direct_items':33,'visual':{'decoded':282,'collections':read(full,V)['collection_count'],'category_counts':dict(collections.Counter(x['category'] for x in visual))},'audio':{'count':404,'categories':dict(collections.Counter(x['category'] for x in audio)),'actual_files':0,'approved':0,'rights_records':0},'motion':{'count':36,'categories':dict(collections.Counter(x['category'] for x in motion)),'templates':8},'pilot':{'frames':1350,'fps':30,'duration_seconds':45,'batches':12,'historical_pause_manifest_unique_hashes':1,'protected_frames':150,'protected_samples':240000,'narration_budget_samples':1603200,'narration_cues':[{'audio_id':x['cue']['audio_id'],'frame_window':[x['start_frame'],x['end_frame_exclusive']],'sample_window':[x['start_sample'],x['end_sample_exclusive']],'budget_seconds':x['budget_samples']/48000} for x in nar],'optional_sfx':3,'preview_probe':probe,'source_png_sequence_redecoded':'NOT_RUN'},'runtime':runtime,'negative_tests':negatives,'baseline_compatibility':read(full,R+'compatibility-report.json'),'baseline_release':read(full,R+'release-readiness-report.json'),'release_gate':'BLOCKED','live_github':'NOT_RUN'}
    return result,snapshot
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source-dir',required=True,type=Path);p.add_argument('--report-dir',required=True,type=Path);a=p.parse_args()
    try:
        r,s=audit(a.source_dir);a.report_dir.mkdir(parents=True,exist_ok=True)
        for n,d in [('v4-readiness-audit.json',r),('source-snapshot.json',s)]: (a.report_dir/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
        print(json.dumps({'status':'PASS','negative_tests':len(r['negative_tests']),'visual':r['visual'],'runtime':r['runtime']},indent=2))
    except Exception as e:print(json.dumps({'status':'FAIL','error':str(e),'release_gate':'BLOCKED'}));sys.exit(1)
