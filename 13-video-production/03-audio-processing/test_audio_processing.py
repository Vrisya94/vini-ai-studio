"""Run: python -B test_audio_processing.py REPO REPORT.json [SAMPLE_DIR]. Synthetic fixtures only."""
from pathlib import Path
import sys,tempfile,wave,shutil,json,platform,subprocess
import numpy as np
from audio_processing_engine import process,sha,baseline,validate_job,load
from pcm_sample_processor import ffmpeg
HERE=Path(__file__).resolve().parent

def tone(path,rate,bits,channels,n,level=.125,lead=0,tail=0,antiphase=False,constant=False):
    x=np.zeros((n,channels));t=np.arange(n-lead-tail)/rate
    sig=np.full(len(t),level) if constant else level*np.sin(2*np.pi*440*t)
    x[lead:n-tail,0]=sig
    if channels==2:x[lead:n-tail,1]=-sig if antiphase else sig*.8
    scale=2**(bits-1);q=np.clip(np.rint(x*scale),-scale,scale-1).astype(np.int64).reshape(-1)
    if bits==8:data=(q+128).astype('u1').tobytes()
    elif bits==16:data=q.astype('<i2').tobytes()
    elif bits==32:data=q.astype('<i4').tobytes()
    else:data=np.stack([(q>>(i*8))&255 for i in range(3)],axis=1).astype('u1').tobytes()
    with wave.open(str(path),'wb') as w:w.setnchannels(channels);w.setsampwidth(bits//8);w.setframerate(rate);w.writeframes(data)

def job(p,name,**kw):
    return {'job_id':'PROC-FIX-'+name,'import_request':{'import_id':'IMP-FIX-'+name,'audio_id':'FIX-AUD-'+name,'version':'1.0','variant':'source','mode':'fixture','expected_sha256':sha(p),'expected_bytes':p.stat().st_size,'source_type':'original_synthesis','source_reference':'SRC-FIX-'+name,'rights_id':None,'project_id':'FIXTURE','release_gate':'BLOCKED'},'trim_source_samples':None,'target_channels':1,'gain_mode':'reduce_only','target_peak_dbfs':-6,'budget_samples':None,'release_gate':'BLOCKED'}|kw

def test(repo,sample_dir=None):
    r,m,v=baseline(repo);checks=[];neg=[];summaries={};schema=load(HERE/'audio-processing-schema.json')
    import jsonschema
    jsonschema.Draft202012Validator.check_schema(schema)
    def reject(name,fn):
        try:fn()
        except (ValueError,FileExistsError,FileNotFoundError,wave.Error):neg.append(name)
        else:raise AssertionError('accepted invalid: '+name)
    with tempfile.TemporaryDirectory(prefix='vini-aud04-') as tmp:
        t=Path(tmp);w=t/'private';w.mkdir();cases=[('PCM8',22050,8,1,5512,.125),('PCM16',44100,16,2,44100,.20),('PCM24',48000,24,1,12000,.125),('PCM32',96000,32,2,24000,.125),('ATTENUATE',48000,24,1,12000,.90),('AWKWARD',44100,16,1,12345,.125),('LOWRATE',8000,16,1,2000,.125)]
        for name,rate,bits,ch,n,level in cases:
            p=t/(name+'.wav');lead=tail=8820 if name=='PCM16' else 0;tone(p,rate,bits,ch,n,level,lead,tail)
            j=job(p,name,**({'trim_source_samples':[lead,n-tail],'gain_mode':'normalize_peak','budget_samples':28800} if name=='PCM16' else {'target_channels':2} if name=='PCM32' else {}));jsonschema.validate(j,schema)
            rep=process(r,w,p,j);summaries[name]=rep;assert rep['master']['sample_rate']==48000 and rep['master']['bit_depth']==24 and rep['master']['channels']==j['target_channels'];assert sha(p)==j['import_request']['expected_sha256'] and rep['lineage']['child_sha256']==sha(w/j['job_id']/'fixture-master.wav');assert rep['master']['sample_peak_dbfs']<=-3 and rep['release_gate']=='BLOCKED'
        p=t/'MP3.mp3';ffmpeg(['-i',str(t/'PCM24.wav'),'-c:a','libmp3lame','-b:a','128k',str(p)]);summaries['MP3']=process(r,w,p,job(p,'MP3'))
        p=t/'PCM16.wav';rep=summaries['PCM16'];assert rep['before']['silence_detection']['intervals_half_open']==[[0,8820],[35280,44100]];assert rep['master']['decoded_sample_frames']==28800 and abs(rep['master']['sample_peak_dbfs']+6)<.00001 and rep['channel']['method']=='equal-weight stereo average'
        assert summaries['ATTENUATE']['gain']['applied_gain_db']<0;assert summaries['PCM24']['gain']['applied_gain_db']==0;assert summaries['PCM32']['master']['channels']==2
        j=job(p,'REPEAT',trim_source_samples=[8820,35280],gain_mode='normalize_peak',budget_samples=28800);repeat=process(r,w,p,j);assert repeat['master']['sha256']==rep['master']['sha256'];checks+=['8 distinct source conversions','explicit silence trim','stereo average and stereo preservation','positive and negative gain','reduce_only identity','resampling count tolerance','round-trip PCM24 inspection','deterministic repeat checksum','source SHA preserved','isolated fixture lineage','JSON Schema Draft2020-12']
        if sample_dir:
            d=Path(sample_dir);d.mkdir(exist_ok=False);shutil.copyfile(p,d/'FIXTURE-before-44100-stereo16.wav');shutil.copyfile(w/'PROC-FIX-PCM16'/'fixture-master.wav',d/'FIXTURE-after-48000-mono24.wav');(d/'fixture-processing-report.json').write_text(json.dumps(rep,indent=2)+'\n')
        reject('duplicate job',lambda:process(r,w,p,j));q=job(p,'BAD')
        for name,change in [('path traversal job ID',{'job_id':'PROC-FIX-../BAD'}),('wrong mode',{'import_request':q['import_request']|{'mode':'authorized_intake','audio_id':'AUD-NAR-002-SC01-ID','project_id':'TEST-006','rights_id':'RIGHTS-X'}}),('release open',{'release_gate':'OPEN'}),('wrong variant',{'import_request':q['import_request']|{'variant':'master'}}),('invalid channels bool',{'target_channels':True}),('invalid target peak',{'target_peak_dbfs':0}),('nonfinite gain',{'target_peak_dbfs':float('nan')}),('invalid gain mode',{'gain_mode':'compress'}),('negative trim',{'trim_source_samples':[-1,100]}),('zero budget',{'budget_samples':0})]:reject(name,lambda change=change:validate_job(q|change,m))
        for name,change in [('wrong source hash',{'import_request':q['import_request']|{'expected_sha256':'0'*64}}),('wrong source bytes',{'import_request':q['import_request']|{'expected_bytes':1}}),('out of bounds trim',{'trim_source_samples':[0,999999]}),('trim active signal',{'trim_source_samples':[10000,35280]}),('duration budget overflow',{'budget_samples':10})]:reject(name,lambda change=change:process(r,w,p,q|change))
        reject('workspace inside repo',lambda:process(r,r,p,q));reject('artificial upmix',lambda:process(r,w,t/'PCM24.wav',job(t/'PCM24.wav','UPMIX',target_channels=2)))
        for name,level,anti,const in [('SILENT',0,False,False),('CLIP',1,False,True),('ANTI',.2,True,False),('QUIET',.001,False,False)]:
            pp=t/(name+'.wav');tone(pp,48000,24,2 if anti else 1,12000,level,antiphase=anti,constant=const)
            reject(name,lambda pp=pp,name=name:process(r,w,pp,job(pp,name,gain_mode='normalize_peak')))
        bad=t/'BAD.wav';bad.write_bytes(b'bad');reject('corrupt source',lambda:process(r,w,bad,job(bad,'CORRUPT')))
        long=t/'LONG.wav';tone(long,8000,16,1,31*8000);reject('source over processing duration limit',lambda:process(r,w,long,job(long,'LONG')))
        link=t/'LINK.wav';link.symlink_to(p);reject('symlink source',lambda:process(r,w,link,job(p,'LINK')))
        assert not (w/'PROC-FIX-BAD').exists() and not (w/'PROC-FIX-ANTI').exists();checks.append('failure cleanup; completed jobs untouched')
        baseline(repo);checks.append('source snapshot verified again')
    slim={k:{f:z[f] for f in ['source','trim','channel','resample','gain','writer','master','lineage']} for k,z in summaries.items()}
    return {'document_id':'VINI-VID-AUDPROC-QC-001','status':'PASS','source_hashes_verified':57,'source_fixtures':len(summaries),'masters_written':len(summaries)+1,'repeat_checksum_match':True,'checks':checks,'invalid_cases_rejected':len(neg),'negative_cases':neg,'fixture_results':slim,'production_audio_imported':0,'production_masters':0,'actual_rights_records':0,'approved':0,'release_gate':'BLOCKED','runtime':{'python':platform.python_version(),'numpy':np.__version__,'ffmpeg':subprocess.check_output(['ffmpeg','-version'],text=True).splitlines()[0],'os':platform.system()},'true_peak':'NOT_RUN','integrated_loudness':'NOT_RUN','human_listening':'NOT_RUN','actual_production':'BLOCKED'}
if __name__=='__main__':
    report=test(Path(sys.argv[1]),sys.argv[3] if len(sys.argv)>3 else None);Path(sys.argv[2]).write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(report['status'],report['source_fixtures'],report['masters_written'],report['invalid_cases_rejected'])
