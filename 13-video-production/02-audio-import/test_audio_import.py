"""Run in authorized development runtime: python test_audio_import.py REPO REPORT.json.
REPO contains baseline files; output is separate from repository. No real rights granted."""
from pathlib import Path
import copy,json,math,struct,sys,tempfile,wave,subprocess,hashlib,datetime
from audio_import_manager import baseline,load,validate_request,preflight,stage,validate_derivative
from audio_file_validator import inspect,candidate,sha,require
from license_scope_validator import validate_scope,SCOPES
HERE=Path(__file__).resolve().parent

def test(repo):
    assets=baseline(repo); overlay=load(HERE/'rights-consent-overlay.json'); assert overlay['records']==[]
    negatives=[]; checks=[]; reports={}; args=dict(territory='Indonesia',platform='private-review',as_of='2026-12-12')
    def reject(name,fn):
        try: fn()
        except (ValueError,KeyError,FileExistsError,FileNotFoundError,wave.Error): negatives.append(name)
        else: raise AssertionError('accepted invalid: '+name)
    def tone(p,bits=24,rate=48000,ch=1,sec=.25,level=.125,constant=False):
        n=int(rate*sec); scale=2**(bits-1); data=bytearray()
        for i in range(n):
            v=int(level*(scale-1)*(1 if constant else math.sin(2*math.pi*440*i/rate)))
            for _ in range(ch): data.extend(bytes([v+128]) if bits==8 else v.to_bytes(bits//8,'little',signed=True))
        with wave.open(str(p),'wb') as w: w.setparams((ch,bits//8,rate,n,'NONE','not compressed')); w.writeframes(data)
    with tempfile.TemporaryDirectory(prefix='vini-aud03-') as tmp:
        t=Path(tmp); w=t/'workspace'; w.mkdir()
        for name,bits,rate,ch,level in [('pcm8',8,22050,1,.125),('pcm16',16,44100,2,.125),('pcm24',24,48000,1,.125),('pcm32',32,96000,2,.125),('silent',24,48000,1,0),('clipped',24,48000,1,1)]:
            p=t/(name+'.wav'); tone(p,bits,rate,ch,level=level,constant=name=='clipped'); reports[name]=inspect(p); assert reports[name]['decoded_sample_frames']==int(rate*.25)
        mp=t/'fixture.mp3'; subprocess.run(['ffmpeg','-v','error','-nostdin','-i',str(t/'pcm24.wav'),'-c:a','libmp3lame','-b:a','128k',str(mp)],check=True,timeout=60); reports['mp3']=inspect(mp)
        assert reports['silent']['silent'] and reports['clipped']['full_scale_samples']==12000
        a=assets['AUD-NAR-002-SC05-ID']; assert candidate(reports['pcm24'],a,129600)['status']=='TECHNICAL_CANDIDATE'; assert candidate(reports['pcm16'],a,129600)['status']=='REVIEW_REQUIRED'; assert candidate(reports['silent'],a,129600)['status']=='REVIEW_REQUIRED'; assert candidate(reports['clipped'],a,129600)['status']=='REVIEW_REQUIRED'; assert 'TIMING_BUDGET' in candidate(reports['pcm24'],a,11999)['reasons']; checks.extend(['7 media decodes','exact PCM frames','silence/full scale detection','master format and timing candidates'])
        p=t/'pcm24.wav'; r={'import_id':'IMP-FIX-001','audio_id':'FIX-AUD-TONE-001','version':'1.0','variant':'source','mode':'fixture','expected_sha256':sha(p),'expected_bytes':p.stat().st_size,'source_type':'original_synthesis','source_reference':'SRC-FIX-001','rights_id':None,'project_id':'FIXTURE','release_gate':'BLOCKED'}
        x=stage(repo,w,p,r,overlay,**args); assert x['status']=='FIXTURE_ONLY' and sha(w/r['import_id']/'source.wav')==sha(p); checks.append('private fixture staging and hash verification')
        reject('duplicate import',lambda:stage(repo,w,p,r,overlay,**args))
        reject('workspace inside source repo',lambda:stage(repo,repo,p,r,overlay,**args))
        reject('invalid import ID',lambda:validate_request(r|{'import_id':'IMP-../BAD'}))
        reject('fixture uses production ID',lambda:validate_request(r|{'audio_id':a['audio_id']}))
        reject('fixture rights provided',lambda:validate_request(r|{'rights_id':'RIGHTS-TEST'}))
        reject('changed checksum',lambda:preflight(repo,p,r|{'expected_sha256':'0'*64},overlay,**args))
        reject('changed bytes',lambda:preflight(repo,p,r|{'expected_bytes':1},overlay,**args))
        reject('release enabled',lambda:validate_request(r|{'release_gate':'OPEN'}))
        reject('unknown source type',lambda:validate_request(r|{'source_type':'unknown'}))
        bad=t/'bad.wav'; bad.write_bytes(b'bad'); reject('bad WAV header',lambda:inspect(bad))
        trunc=t/'truncated.wav'; trunc.write_bytes(p.read_bytes()[:-4]); reject('truncated WAV',lambda:inspect(trunc))
        fake=t/'fake.mp3'; fake.write_bytes(p.read_bytes()); reject('wrong format',lambda:inspect(fake))
        other=t/'source.ogg'; other.write_bytes(b'foo'); reject('unsupported format',lambda:inspect(other))
        link=t/'link.wav'; link.symlink_to(p); reject('symlink input',lambda:inspect(link))
        many=t/'three.wav'; tone(many,ch=3); reject('three channels',lambda:inspect(many))
        too=t/'rate.wav'; tone(too,rate=6000); reject('unsupported rate',lambda:inspect(too))
        # Simulated metadata ONLY, tied to a synthetic namespace, never entered into real register.
        rq=r|{'rights_id':'RIGHTS-TEST-ONLY','project_id':'TEST-SCOPE','variant':'source'}
        m={'rights_id':rq['rights_id'],'source':{'type':'original_synthesis','source_reference':rq['source_reference']},'license':{'identifier':'FIXTURE-NOT-A-LICENSE','terms_reviewed_on':'2026-12-01','effective_date':'2026-12-01','expiry_date':'2026-12-31','no_expiry_verified':False,'territory':'Indonesia','platforms':['private-review']},'review':{'reviewed_on':'2026-12-01','review_due_on':'2026-12-31','reviewer_role':'fixture-reviewer','license_status':'Cleared','conditions_met':True},'permissions':{k:'Allowed' if k in ('local_production','editing') else 'Not allowed' for k in SCOPES},'evidence_references':['EVID-FIXTURE-ONLY'],'evidence_verified':True,'affected_projects':['TEST-SCOPE'],'intended_uses':['local_production','editing'],'restrictions':[],'attribution':{'required':False,'conditions':[]},'linked_assets':[{'audio_id':rq['audio_id'],'version':'1.0','variants':['source']} ]}
        rec={'metadata':m,'file_bindings':[{k:rq[k] for k in ('audio_id','version','variant')}|{'sha256':rq['expected_sha256']}]}
        assert validate_scope(rec,rq,['local_production','editing'],**args)['status']=='METADATA_PREFLIGHT_PASS'; checks.append('simulated rights scope metadata validation; no actual clearance')
        for scope in ['commercial_use','finished_product_distribution','repository_storage','skill_package_distribution','standalone_audio_redistribution','third_party_ai_processing','voice_cloning','ai_training','sync_with_visuals']:
            reject('scope not allowed: '+scope,lambda scope=scope:validate_scope(rec,rq,[scope],**args))
        for name,change in [('pending',lambda x:x['metadata']['review'].update(license_status='Pending')),('unverified evidence',lambda x:x['metadata'].update(evidence_verified=False)),('expired license',lambda x:x['metadata']['license'].update(expiry_date='2026-12-02')),('missing binding',lambda x:x.update(file_bindings=[])),('duplicate binding',lambda x:x['file_bindings'].append(x['file_bindings'][0])),('conditional license',lambda x:x['metadata'].update(restrictions=['review required']))]:
            z=copy.deepcopy(rec);change(z);reject(name,lambda z=z:validate_scope(z,rq,['local_production'],**args))
        reject('wrong territory',lambda:validate_scope(rec,rq,['local_production'],**(args|{'territory':'Other'})))
        reject('wrong project',lambda:validate_scope(rec,rq|{'project_id':'OTHER'},['local_production'],**args))
        real=r|{'mode':'authorized_intake','audio_id':a['audio_id'],'rights_id':'RIGHTS-TEST-ONLY','project_id':'TEST-006'}
        reject('empty real rights register',lambda:preflight(repo,p,real,overlay,**args))
        reject('production stage disabled',lambda:stage(repo,w,p,real,overlay,**args))
        reject('fixture derivative prohibited',lambda:validate_derivative(x,x,{},overlay,**args))
        # Schema and runtime validator agree for fixture example.
        try:
            import jsonschema
            schema=load(HERE/'audio-import-schema.json');jsonschema.Draft202012Validator.check_schema(schema);jsonschema.validate(r,schema);schema_status='PASS'
        except ImportError: schema_status='NOT_RUN'
    return {'status':'PASS','registered_audio_ids':len(assets),'production_audio_imported':0,'production_audio_approved':0,'actual_rights_records':0,'fixture_decodes':len(reports),'fixture_staged':1,'fixture_reports':reports,'checks':checks,'invalid_cases_rejected':len(negatives),'negative_cases':negatives,'json_schema_validation':schema_status,'release_gate':'BLOCKED','rights_scope_test':'synthetic metadata only; not permission','production_positive_intake':'NOT_RUN','audio_processing':'NOT_RUN','actual_listening':'NOT_RUN'}

if __name__=='__main__':
    result=test(Path(sys.argv[1])); Path(sys.argv[2]).write_text(json.dumps(result,indent=2)+'\n'); print(result['status'],result['fixture_decodes'],result['invalid_cases_rejected'])
