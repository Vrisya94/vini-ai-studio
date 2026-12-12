#!/usr/bin/env python3
"""Run read-only regression and synthetic fixture tests. No user audio is needed."""
import sys,json,copy,tempfile,wave,struct
from pathlib import Path
sys.dont_write_bytecode=True
DIR=Path(__file__).resolve().parent; T=DIR.parent/'07-motion-timeline'
import importlib.util
s=importlib.util.spec_from_file_location('sync10',T/'sample-audio-motion-sync.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
d=m.load('duration10',T/'audio-duration-validator.py');ctx=m.context();cues=ctx['cues'];subs=ctx['subs'];vp=ctx['visual'];audio=ctx['audio'];checks=[];neg=[]
def check(ok,msg):
    if not ok:raise AssertionError(msg)
def reject(name,fn):
    try:fn()
    except (ValueError,KeyError,TypeError,IndexError,wave.Error):neg.append(name);return
    raise AssertionError('accepted invalid: '+name)
# Whole project: exact visual payload parity and half-open cue/subtitle semantics.
counts={'pilot_frames':0,'protected_frames':0,'planned_narration_frames':0,'planned_sfx_frames':0,'draft_subtitle_frames':0,'sample_clock_coverage':0}
for f in range(1350):
    x=m.sample(ctx,f);orig=ctx['visual_evaluator'].sample_validated(vp,ctx['visual_ctx'],f);check(x['visual']==orig,'visual parity');check(x['sample_interval']==[f*1600,(f+1)*1600],'clock');check(not x['actual_audio_enabled'] and not x['subtitle_enabled'] and x['release_gate']=='BLOCKED','gate');counts['pilot_frames']+=1;counts['sample_clock_coverage']+=1600
    if orig['protected_pause']:
        check(not x['planned_audio_cue_ids'] and not x['draft_subtitle_ids'] and orig['scene_id']=='SCENE-005','protected');counts['protected_frames']+=1
    counts['planned_narration_frames']+=sum(c['cue_id'] in x['planned_audio_cue_ids'] and c['cue']['category']=='narration' for c in cues)
    counts['planned_sfx_frames']+=sum(c['cue_id'] in x['planned_audio_cue_ids'] and c['cue']['category']=='sfx' for c in cues)
    counts['draft_subtitle_frames']+=len(x['draft_subtitle_ids'])
check(counts=={'pilot_frames':1350,'protected_frames':150,'planned_narration_frames':1002,'planned_sfx_frames':39,'draft_subtitle_frames':1002,'sample_clock_coverage':2160000},'totals')
checks.append('1350 exact visual parity / sample clock / disabled cue and subtitle / protected pause')
# Every cue: exact-fit, one-sample-short, one-sample-over, late offset.
for c in cues:
    n=c['budget_samples'];r=audio[c['cue']['audio_id']]
    for actual,offset,expected in [(n,0,'PASS'),(n-1,0,'PASS'),(n+1,0,'FAIL'),(n,1,'FAIL'),(n-1,1,'PASS')]:
        v=d.report(c,r,simulated_samples=actual,offset=offset);check(v['timing_status']==expected and v['release_gate']=='BLOCKED' and v['measurement'] is None,'budget')
checks.append('45 exact-sample simulated duration cases across all 9 cues')
c=cues[4];r=audio[c['cue']['audio_id']];check(d.budget(c,129601)['protected_overlap_samples']==1,'one sample intrusion');check(d.samples('2.7')==129600,'decimal');check(d.samples('0.0000625')==3,'sample precision')
for name,val in [('zero',0),('negative',-1),('fractional',1.5),('bool',True)]:reject(name,lambda v=val:d.budget(c,v))
for name,val in [('NaN','NaN'),('infinity','Infinity'),('fractional sample','0.00001'),('invalid decimal','abc')]:reject(name,lambda v=val:d.samples(v))
reject('negative offset',lambda:d.budget(c,1,-1));reject('unknown version',lambda:d.report(c,dict(r,version='2.0'),simulated_samples=1));reject('frame 1350',lambda:m.sample(ctx,1350));reject('negative frame',lambda:m.sample(ctx,-1));reject('fractional frame',lambda:m.sample(ctx,1.5))
# Synthetic silent PCM test fixture, ephemeral only. Not approved audio or a listening test.
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/r['planned_master_filename']
    def fixture(path,rate=48000,ch=1,width=3,n=48000):
        with wave.open(str(path),'wb') as w:w.setnchannels(ch);w.setsampwidth(width);w.setframerate(rate);w.writeframes(bytes(n*ch*width))
    fixture(p);v=d.report(c,r,wav_path=p);check(v['measurement']['sample_frames']==48000 and v['timing_status']=='PASS' and v['filename_status']=='PASS' and v['index_file_match']=='BLOCKED' and v['release_gate']=='BLOCKED','wav preflight')
    q=Path(tmp)/'wrong.wav';fixture(q);check(d.report(c,r,wav_path=q)['filename_status']=='FAIL','filename mismatch')
    fixture(q,ch=2);reject('stereo speech',lambda:d.report(c,r,wav_path=q));fixture(q,rate=44100);reject('wrong rate',lambda:d.report(c,r,wav_path=q));fixture(q,width=2);reject('wrong depth',lambda:d.report(c,r,wav_path=q));q.write_bytes(p.read_bytes()[:-1]);reject('truncated WAV',lambda:d.report(c,r,wav_path=q));q.write_bytes(b'not a wave');reject('invalid WAV',lambda:d.report(c,r,wav_path=q))
    fixture(q,ch=2);check(d.inspect_wav(q,[1,2])['channels']==2,'stereo permitted SFX format')
checks.append('actual synthetic WAV PCM parser, filename, sample count, hash, blocked index/rights; stereo format candidate')
# Schedule and subtitle mutations.
for name,fn in [('cue activated',lambda c,s:c[0].update(enabled=True)),('sample clock altered',lambda c,s:c[0].update(start_sample=0)),('cue ID changed',lambda c,s:c[0].update(cue_id='UNKNOWN')),('cue timing changed',lambda c,s:c[4].update(end_frame_exclusive=1051)),('actual SHA supplied',lambda c,s:c[0].update(actual_sha256='a'*64)),('subtitle activated',lambda c,s:s[0].update(enabled=True)),('subtitle text changed',lambda c,s:s[0].update(text='changed')),('subtitle extended',lambda c,s:s[4].update(end_frame_exclusive=1051))]:
    a,b=copy.deepcopy(cues),copy.deepcopy(subs);fn(a,b);reject(name,lambda:m.validate_schedule(a,b,vp))
# Source hash tampering rejected in isolated file, never mutate source.
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'fake.json';p.write_text('{}');reject('source hash mismatch',lambda:m.verified(Path(tmp),p.name,'0'*64))
checks.append('fail-closed invalid inputs and source integrity')
print(json.dumps(dict(status='PASS',checks=checks,counts=counts,simulated_duration_cases=45,negative_cases_rejected=neg,negative_count=len(neg),runtime_visual='NOT_RUN',actual_audio_sync='NOT_RUN',actual_silence='NOT_RUN',release_gate='BLOCKED'),indent=2))
