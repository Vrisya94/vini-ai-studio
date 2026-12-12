"""Reproducible bounded tests; run in authorized Linux environment, not MacBook."""
import hashlib,io,json,sys,tempfile,time,copy
from pathlib import Path
from PIL import Image
from runtime_jobs import Job,batches,estimate,preflight,validate,CFG
from verified_asset_staging import stage,check_tree,sha
from runtime_capability_probe import probe
from synthetic_encoding_test import encoding_test
HERE=Path(__file__).resolve().parent

def tests(full,lite,fixture):
    start=time.monotonic(); snap=json.loads((HERE/'runtime-source-snapshot.json').read_text());root=HERE.parent
    assert all(sha(root/p)==h for p,h in snap['step01_files'].items())
    example=json.loads((HERE/'example-job-manifest.json').read_text()); assert len(batches(example))==12 and batches(example)[-1]==(1320,1350)
    m=dict(example,job_id='SYNTHETIC-BATCH-TEST',kind='synthetic_fixture',total_frames=7,batch_frames=3,input_sha256=hashlib.sha256(b'fixture RGB v1').hexdigest());validate(m)
    rejected=[]
    def bad(name,fn):
        try:fn()
        except Exception:rejected.append(name)
        else:raise AssertionError('not rejected '+name)
    def image(i):
        b=io.BytesIO();Image.new('RGB',(960,540),(i*15,40,100)).save(b,format='PNG');return b.getvalue()
    with tempfile.TemporaryDirectory(prefix='vini-runtime-test-') as tmp:
        p=Path(tmp);cap=probe(p);pf=preflight(example,p)
        full_report=stage(full,p/'full');lite_report=stage(lite,p/'lite',full);assert full_report['original_png_verified']==lite_report['original_png_verified']==282
        bad('missing Lite asset root',lambda:stage(lite,p/'no-assets'));bad('existing staging destination',lambda:stage(full,p/'full'));bad('overlapping staging source',lambda:stage(full,Path(full)/'bad'));bad('wrong edition as external assets',lambda:stage(lite,p/'wrong',lite))
        # small tampered tree: manifest is pinned and membership checked before copying
        import shutil
        q=p/'tampered';shutil.copytree(lite,q);(q/'SKILL.md').write_text('tampered');bad('tampered source member',lambda:stage(q,p/'bad'));shutil.rmtree(q)
        for k,v in [('job_id','../escape'),('batch_frames',121),('total_frames',True),('audio_enabled',True),('publication_enabled',True),('input_sha256','nohash')]:bad('invalid '+k,lambda k=k,v=v:validate(dict(m,**{k:v})))
        bad('extra manifest field',lambda:validate(dict(m,extra=1)));bad('low disk',lambda:preflight(m,p,free_bytes=1));bad('low memory',lambda:preflight(m,p,available_memory=1));bad('disk ceiling exceeded',lambda:preflight(dict(example,profile='full_hd',total_frames=3600),p))
        calls=[]
        def render(i):calls.append(i);return image(i)
        first=Job(p,m).run(render,max_batches=1);assert first['completed_frames']==3 and calls==[0,1,2]
        def fail(i):
            if i==4:raise RuntimeError('simulated interruption')
            return image(i)
        bad('interrupted callback',lambda:Job(p,m).run(fail));assert Job(p,m).verify()==[(0,3)]
        resume=Job(p,m).run(render);assert resume['completed_frames']==7 and calls==list(range(7));again=Job(p,m).run(render);assert again['new_batches']==0 and calls==list(range(7))
        bad('changed manifest identity',lambda:Job(p,dict(m,input_sha256='0'*64)).run(render))
        bad('wrong PNG',lambda:Job(p,dict(m,job_id='BAD-PNG')).run(lambda i:b'not PNG'))
        j=Job(p,dict(m,job_id='DEADLINE'));j.deadline=time.monotonic()-1;bad('expired deadline',lambda:j.run(render));assert j.verify()==[]
        q=p/m['job_id']/'batch-000003-000006'/'frame-000004.png';q.write_bytes(image(0));bad('corrupt checkpoint frame',lambda:Job(p,m).run(render))
        orphan=Job(p,dict(m,job_id='ORPHAN'));orphan.run(render,max_batches=1);(orphan.root/'.partial-orphan').mkdir();bad('orphan partial rejected',lambda:orphan.run(render))
        enc=encoding_test(fixture)
    return {'document_id':'VINI-VID-RUNTIME-QC-001','status':'PASS','scope':'development fixture and staging only','capability':cap,'source_step01_hashes':len(snap['step01_files']),'staging_full':full_report,'staging_lite':lite_report,'pilot_estimate':pf,'pilot_batch_count':12,'fixture_batch_test':{'first':first,'resume':resume,'idempotent':again,'completed_frames':7,'interrupted_batch_restarted':True},'synthetic_encoding':enc,'negative_tests_rejected':len(rejected),'negative_tests':rejected,'elapsed_seconds':round(time.monotonic()-start,3),'not_run':['external cloud','live GitHub','MacBook benchmark','full pilot MP4','actual speech','production audio mixing','OS-enforced quotas','power-loss durability'],'release_gate':'BLOCKED'}
if __name__=='__main__':
    print(json.dumps(tests(*sys.argv[1:]),indent=2))
