"""Conservative metadata checks, not authentication or legal clearance."""
from datetime import date
import re
from audio_file_validator import require
SCOPES={'local_production','editing','sync_with_visuals','finished_product_distribution','commercial_use','standalone_audio_redistribution','repository_storage','skill_package_distribution','third_party_ai_processing','ai_training','voice_cloning'}
TYPES={'original_synthesis','adult_performer','licensed_synthetic','third_party_licensed','public_domain_or_cc0','extracted_audio'}

def day(value):
    require(isinstance(value,str) and bool(re.fullmatch(r'\d{4}-\d{2}-\d{2}',value)),'date missing/invalid'); return date.fromisoformat(value)

def validate_scope(record,request,uses,*,territory,platform,as_of):
    m=record['metadata']; source=m['source']; lic=m['license']; rev=m['review']; permissions=m['permissions']; now=day(as_of)
    require(isinstance(uses,(list,set,tuple)) and uses and set(uses)<=SCOPES-{'ai_training','voice_cloning'},'scope invalid or prohibited')
    require(m['rights_id']==request['rights_id'] and source['type']==request['source_type'] and source['type'] in TYPES and source['source_reference']==request['source_reference'],'rights/source mismatch')
    require(m['evidence_verified'] is True and rev['license_status']=='Cleared' and rev['conditions_met'] is True,'rights review incomplete')
    require(bool(rev['reviewer_role']) and bool(m['evidence_references']) and all(isinstance(x,str) and re.fullmatch(r'EVID-[A-Z0-9-]{1,50}',x) for x in m['evidence_references']),'opaque evidence reference required')
    require(day(rev['reviewed_on'])<=now<=day(rev['review_due_on']) and day(lic['terms_reviewed_on'])<=now and day(lic['effective_date'])<=now,'review/effective date invalid')
    require((lic['expiry_date'] is None and lic['no_expiry_verified'] is True) or (lic['expiry_date'] is not None and now<=day(lic['expiry_date'])),'license expired/unverified')
    require(bool(lic['identifier']) and (lic['territory']==territory or lic['territory']=='Worldwide') and platform in lic['platforms'] and request['project_id'] in m['affected_projects'],'license destination/project mismatch')
    require(set(permissions)==SCOPES and all(x in ('Allowed','Not allowed','Unknown','Not applicable') for x in permissions.values()),'permission matrix invalid')
    require(all(permissions.get(x)=='Allowed' and x in m['intended_uses'] for x in uses),'scope not cleared')
    require(permissions['voice_cloning']!='Allowed' and permissions['ai_training']!='Allowed','cloning/training out of scope')
    # Conservative: conditional obligations need separate future review; never interpret free-text conditions.
    require(m['restrictions']==[] and m['attribution']['conditions']==[] and m['attribution']['required'] is False,'conditional rights require manual adjudication')
    if source['type']=='licensed_synthetic': require(all(source.get(k) for k in ('provider','model_version','service_plan','terms_version')),'synthetic license details absent')
    k={x:request[x] for x in ('audio_id','version','variant')}
    require(sum(a['audio_id']==k['audio_id'] and a['version']==k['version'] and k['variant'] in a['variants'] for a in m['linked_assets'])==1,'asset/version/variant not covered')
    require(sum(all(b.get(x)==v for x,v in k.items()) and b.get('sha256')==request['expected_sha256'] for b in record['file_bindings'])==1,'exact file binding absent/ambiguous')
    return {'status':'METADATA_PREFLIGHT_PASS','evidence_authentication':'MANUAL_REQUIRED','release_gate':'BLOCKED'}

def find_record(overlay,rights_id):
    matches=[x for x in overlay['records'] if x['metadata']['rights_id']==rights_id]; require(len(matches)==1,'rights record missing/ambiguous'); return matches[0]
