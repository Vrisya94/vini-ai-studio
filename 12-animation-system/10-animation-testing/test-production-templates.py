#!/usr/bin/env python3
"""Run with complete repository in compatible environment; no rendering or writes."""
import copy,importlib.util,json,sys
from pathlib import Path
sys.dont_write_bytecode=True
A=Path(__file__).resolve().parents[1];B=A/'08-animation-templates';s=importlib.util.spec_from_file_location('gen11',B/'production-plan-generator.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def run():
    L=m.load_library();briefs=m.read(B/'example-animation-briefs.json');plans=m.read(B/'example-production-plans.json');assert len(briefs)==len(plans)==8
    stats={'templates':8,'visual_ids':len(L['visual']),'audio_ids':len(L['audio']),'motion_ids':len(L['motion']),'source_checksums':len(L['snapshot']),'png_checksums':0,'scenes':0,'project_frames':0,'geometry_samples':0,'minimum_safe_margin':1,'audio_cues':0,'unbound_requests':0,'protected_frames':0,'negative_cases':[]}
    for v in L['visual'].values():assert m.sha(m.ROOT/v['repository_path'])==v['sha256'];stats['png_checksums']+=1
    for brief,plan in zip(briefs,plans):
        assert plan==m.generate(brief,L);g=m.validate(plan,L);stats['geometry_samples']+=g['geometry_samples'];stats['minimum_safe_margin']=min(stats['minimum_safe_margin'],g['minimum_safe_margin']);stats['project_frames']+=plan['total_frames'];stats['scenes']+=len(plan['scenes']);stats['audio_cues']+=len(plan['audio_cues']);stats['unbound_requests']+=len(plan['narration_requests']);assert plan['total_frames']==brief['duration_seconds']*30
        cursor=0
        for sc in plan['scenes']:
            a,b=sc['start_frame'],sc['end_frame_exclusive'];assert a==cursor and b>a;cursor=b
            obj=next(t for t in sc['tracks'] if t['kind']=='object')['asset_id']
            for cue in [c for c in plan['audio_cues'] if c['scene_id']==sc['scene_id']]:
                ar=L['audio'][cue['audio_id']];assert obj in ar['related_visual_assets'] and ar['language']==cue['language'] and a<=cue['start_frame']<cue['end_frame_exclusive']<=b and cue['enabled'] is False and cue['actual_file'] is None and cue['start_sample']==cue['start_frame']*1600 and cue['end_sample_exclusive']==cue['end_frame_exclusive']*1600
            for req in [x for x in plan['narration_requests'] if x['scene_id']==sc['scene_id']]:assert req['audio_id'] is None and req['enabled'] is False and a<=req['start_frame']<req['end_frame_exclusive']<=b
            if sc['kind']=='question':
                x,y=sc['protected_pause_frames'];assert y-x==150 and y==b and not sc['motion_clips'] and L['visual'][obj]['variant']=='illustration';stats['protected_frames']+=150
                assert all(c['end_frame_exclusive']<=x or c['start_frame']>=y for c in plan['audio_cues']+plan['narration_requests']+plan['subtitle_drafts']);assert plan['scenes'][plan['scenes'].index(sc)+1]['kind']=='answer'
        assert cursor==plan['total_frames'] and all(not plan[k] for k in ['audio_enabled','subtitle_enabled','cloud_enabled','actual_outputs']) and plan['release_gate']=='BLOCKED'
    def reject(name,original,change,fn):
        obj=copy.deepcopy(original);change(obj)
        try:fn(obj,L)
        except (ValueError,KeyError,TypeError):stats['negative_cases'].append(name)
        else:raise AssertionError('accepted invalid input: '+name)
    b=briefs[1];quiz=briefs[5];story=briefs[4];short=briefs[7]
    for name,orig,change in [('unknown template',b,lambda x:x.update(template_id='INVALID')),('unknown asset',b,lambda x:x['items'][0].update(asset_id='INVALID')),('wrong collection',b,lambda x:x['items'][0].update(asset_id='GFX-ALPHABET-A')),('too short',b,lambda x:x.update(duration_seconds=6)),('noninteger time',b,lambda x:x.update(duration_seconds=60.5)),('unsupported portrait',b,lambda x:x.update(output_profile='portrait')),('invalid language',b,lambda x:x.update(language='xx')),('unsupported age',b,lambda x:x.update(audience_age=[2,3])),('duplicate concept',b,lambda x:x['items'].append(x['items'][0])),('quiz answer label',quiz,lambda x:x['items'][0].update(asset_id='GFX-ANIMAL-CAT-BILINGUAL')),('missing story text',story,lambda x:x['items'][0].pop('text')),('short over limit',short,lambda x:x.update(duration_seconds=31)),('extra fields',b,lambda x:x.update(audio_enabled=True)),('invalid project ID',b,lambda x:x.update(project_id='../bad'))]:reject(name,orig,change,m.generate)
    for name,orig,change in [('modified total',plans[1],lambda x:x.update(total_frames=1799)),('audio activation',plans[1],lambda x:x.update(audio_enabled=True)),('invented audio ID',plans[1],lambda x:x['audio_cues'][0].update(audio_id='FAKE')),('changed slot',plans[1],lambda x:x['scenes'][0]['tracks'][1].update(slot_xywh=[0,0,.9,.9])),('invalid preset',plans[1],lambda x:x['scenes'][0]['motion_clips'][0].update(motion_id='MOT-CHAR-EXIT-001')),('shortened pause',plans[5],lambda x:x['scenes'][0].update(protected_pause_frames=[0,2])),('early answer title',plans[5],lambda x:x['scenes'][0]['tracks'][-1].update(text='Kucing')),('rights bypass',plans[1],lambda x:x.update(release_gate='PASS')),('unknown source hash',plans[1],lambda x:x['source_sha256'].update(fake='bad')),('subtitle enable',plans[1],lambda x:x.update(subtitle_enabled=True))]:reject(name,orig,change,m.validate)
    stats['negative_rejected']=len(stats['negative_cases']);return stats
if __name__=='__main__':print(json.dumps(run(),ensure_ascii=False,indent=2))
