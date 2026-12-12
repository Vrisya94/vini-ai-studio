"""Private intake, fixture isolation, and review-only preflight. No network or registry writes."""
from pathlib import Path
import hashlib,json,re,shutil
from audio_file_validator import inspect,candidate,require,sha
from license_scope_validator import validate_scope,find_record,TYPES
HERE=Path(__file__).resolve().parent

def load(p): return json.loads(Path(p).read_text())
def baseline(repo):
    repo=Path(repo).resolve(); snap=load(HERE/'audio-import-source-snapshot.json')
    for path,digest in (snap['v4_sources']|snap['previous_video_production_files']).items(): require(sha(repo/path)==digest,'baseline mismatch: '+path)
    idx=load(repo/'05-audio/audio-asset-index.json'); base=load(repo/'05-audio/audio-rights-register.json'); require(base['records']==[],'base rights changed; review migration')
    assets={a['audio_id']:a for a in idx['records']}; require(len(assets)==len(idx['records'])==404,'master IDs mismatch'); return assets

def validate_request(r):
    keys={'import_id','audio_id','version','variant','mode','expected_sha256','expected_bytes','source_type','source_reference','rights_id','project_id','release_gate'}
    require(type(r) is dict and set(r)==keys,'request fields invalid')
    for k,pat in [('import_id',r'IMP-[A-Z0-9-]{1,50}'),('audio_id',r'(AUD|FIX-AUD)-[A-Z0-9-]+'),('expected_sha256',r'[0-9a-f]{64}'),('source_reference',r'SRC-[A-Z0-9-]{1,50}'),('project_id',r'[A-Z0-9-]{1,80}')]: require(isinstance(r[k],str) and re.fullmatch(pat,r[k]),'invalid '+k)
    require(type(r['expected_bytes']) is int and 0<r['expected_bytes']<=52428800 and r['version']=='1.0' and r['variant'] in ('source','master','distribution') and r['mode'] in ('fixture','authorized_intake') and r['source_type'] in TYPES and r['release_gate']=='BLOCKED','request invalid')
    require(r['rights_id'] is None or isinstance(r['rights_id'],str) and re.fullmatch(r'RIGHTS-[A-Z0-9-]{1,50}',r['rights_id']),'invalid rights ID')
    if r['mode']=='fixture': require(r['audio_id'].startswith('FIX-AUD-') and r['rights_id'] is None and r['project_id']=='FIXTURE' and r['source_type']=='original_synthesis','fixture isolation')
    else: require(r['audio_id'].startswith('AUD-') and r['rights_id'] is not None and r['project_id']!='FIXTURE','production identity/rights required')

def verify_source(p,r):
    p=Path(p); require(p.is_file() and not p.is_symlink() and p.stat().st_size==r['expected_bytes'] and sha(p)==r['expected_sha256'],'source hash/size mismatch')

def preflight(repo,p,r,overlay,*,territory,platform,as_of):
    validate_request(r); assets=baseline(repo); verify_source(p,r)
    if r['mode']=='fixture': rights={'status':'FIXTURE_ONLY','release_gate':'BLOCKED'}
    else:
        require(r['audio_id'] in assets and assets[r['audio_id']]['version']==r['version'],'unknown Audio ID/version')
        require(overlay['base_register_sha256']==load(HERE/'rights-consent-overlay.json')['base_register_sha256'],'rights baseline mismatch')
        rights=validate_scope(find_record(overlay,r['rights_id']),r,['local_production'],territory=territory,platform=platform,as_of=as_of)
    report=inspect(p); require(report['sha256']==r['expected_sha256'] and report['bytes']==r['expected_bytes'],'source changed')
    master=None
    if r['mode']=='authorized_intake' and r['variant']=='master':
        budget=next((x['budget_samples'] for x in load(HERE/'TEST-006-narration-intake-plan.json')['required_narration'] if x['audio_id']==r['audio_id']),None)
        master=candidate(report,assets[r['audio_id']],budget)
    return {'request':r,'inspection':report,'rights_preflight':rights,'master_candidate':master,'status':'FIXTURE_ONLY' if r['mode']=='fixture' else 'INTAKE_PENDING_REVIEW','approval_status':'Pending','audio_enabled':False,'release_gate':'BLOCKED'}

def stage(repo,workspace,p,r,overlay,*,territory,platform,as_of):
    # No production staging enabled in STEP 3; operator may inspect authorized inputs, but not activate production.
    validate_request(r); require(r['mode']=='fixture','production staging disabled; review required in later STEP')
    root=Path(repo).resolve(); w=Path(workspace).resolve(); src=Path(p).resolve()
    require(w!=root and not w.is_relative_to(root) and not root.is_relative_to(w) and not src.is_relative_to(root) and not src.is_relative_to(w),'workspace/source must be private and disjoint from repository')
    require(w.is_dir(),'existing private workspace required')
    record=preflight(root,p,r,overlay,territory=territory,platform=platform,as_of=as_of)
    dest=w/r['import_id']; dest.mkdir(mode=0o700)
    try:
        out=dest/('source'+Path(p).suffix.lower()); shutil.copyfile(p,out); out.chmod(0o600); verify_source(out,r)
        (dest/'intake-report.json').write_text(json.dumps(record,indent=2)+'\n'); (dest/'intake-report.json').chmod(0o600)
    except Exception:
        shutil.rmtree(dest); raise
    return record

def validate_derivative(parent,child,record,overlay,*,territory,platform,as_of):
    # Both inputs must be verified intake records for same asset; no transformation or approval here.
    a,b=parent['request'],child['request']; validate_request(a); validate_request(b)
    require(parent['status']==child['status']=='INTAKE_PENDING_REVIEW' and a['mode']==b['mode']=='authorized_intake' and a['audio_id']==b['audio_id'] and a['version']==b['version'] and (a['variant'],b['variant']) in (('source','master'),('master','distribution')),'invalid derivative identities')
    require(a['expected_sha256']!=b['expected_sha256'] and a['rights_id']==b['rights_id'] and all(x['inspection']['sha256']==x['request']['expected_sha256'] for x in (parent,child)),'invalid lineage/hash')
    require(record['parent_sha256']==a['expected_sha256'] and record['child_sha256']==b['expected_sha256'] and record['audio_id']==a['audio_id'] and record['version']==a['version'] and record['variant']==b['variant'] and record['rights_id']==a['rights_id'] and record['operation'] in ('trim','format_conversion','level_adjustment','distribution_encode') and re.fullmatch(r'REP-[A-Z0-9-]{1,50}',record['processing_report_ref']),'lineage record mismatch')
    for r in (a,b): validate_scope(find_record(overlay,r['rights_id']),r,['local_production','editing'],territory=territory,platform=platform,as_of=as_of)
    return {'status':'LINEAGE_METADATA_PASS','release_gate':'BLOCKED'}
