#!/usr/bin/env python3
"""STEP 10 read-only WAV inspection and exact sample budget; never authorizes use."""
import argparse,json,hashlib,io,wave,struct
from decimal import Decimal,InvalidOperation
from pathlib import Path
DIR=Path(__file__).resolve().parent
RATE=48000; SPF=1600; PAUSE=(1680000,1920000)
def need(ok,msg):
    if not ok:raise ValueError(msg)
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def samples(seconds):
    try:d=Decimal(str(seconds))*RATE
    except (InvalidOperation,ValueError):raise ValueError('invalid decimal duration')
    need(d.is_finite() and d==d.to_integral_value() and 0<=d<=2160000,'seconds must map to integral sample frames within project');return int(d)
def budget(c,n,offset=0):
    need(type(n) is int and n>0 and type(offset) is int and offset>=0,'invalid samples/offset')
    a,b=c['start_sample'],c['end_sample_exclusive'];start=a+offset;end=start+n
    pause_overlap=max(0,min(end,PAUSE[1])-max(start,PAUSE[0]))
    return dict(start_sample=start,end_sample_exclusive=end,actual_sample_frames=n,offset_samples=offset,budget_samples=b-a,overrun_samples=max(0,end-b),protected_overlap_samples=pause_overlap,timing_status='PASS' if a<=start<end<=b and not pause_overlap else 'FAIL')
def inspect_wav(path,allowed_channels):
    p=Path(path);need(p.is_file() and 44<=p.stat().st_size<=100*1024*1024,'missing or unsupported WAV size');raw=p.read_bytes()
    need(raw[:4]==b'RIFF' and raw[8:12]==b'WAVE' and struct.unpack_from('<I',raw,4)[0]+8==len(raw),'invalid RIFF length or container')
    pos=12;chunks={}
    while pos<len(raw):
        need(pos+8<=len(raw),'truncated chunk');tag=raw[pos:pos+4];n=struct.unpack_from('<I',raw,pos+4)[0];beg=pos+8;end=beg+n;need(end+(n%2)<=len(raw),'truncated chunk data')
        if tag in (b'fmt ',b'data'):
            need(tag not in chunks,'duplicate PCM chunk');chunks[tag]=raw[beg:end]
        pos=end+n%2
    need(pos==len(raw) and b'fmt ' in chunks and b'data' in chunks,'missing PCM chunks');fmt=chunks[b'fmt '];need(len(fmt)>=16,'invalid fmt');codec,ch,rate,br,align,bits=struct.unpack_from('<HHIIHH',fmt)
    need(codec==1 and ch in allowed_channels and rate==RATE and bits==24 and align==ch*3 and br==rate*align,'expected PCM 48kHz 24-bit with permitted channels')
    data=chunks[b'data'];need(len(data)>0 and len(data)%align==0,'partial or empty audio sample frame');n=len(data)//align
    with wave.open(io.BytesIO(raw),'rb') as w:
        need(w.getnchannels()==ch and w.getframerate()==rate and w.getsampwidth()==3 and w.getnframes()==n and len(w.readframes(n))==len(data),'PCM parser mismatch')
    return dict(filename=p.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),sample_rate=rate,bit_depth=bits,channels=ch,sample_frames=n,duration_seconds=n/rate,format_status='PASS')
def report(c,record,*,simulated_samples=None,offset=0,wav_path=None):
    need((simulated_samples is None)!=(wav_path is None),'choose exactly one mode');need(c['cue']['audio_id']==record['audio_id'] and c['cue']['version']==record['version'],'audio ID/version mismatch')
    if wav_path is not None:
        need(offset==0,'actual inspection uses fixed start');w=inspect_wav(wav_path,record['master_target']['allowed_channels']);b=budget(c,w['sample_frames']);fname='PASS' if w['filename']==record['planned_master_filename'] else 'FAIL';mode='AUTHORIZED_WAV_INSPECTION';file_match='BLOCKED'
        matches=[f for f in record['files'] if f.get('variant')=='master' and f.get('path')==record['planned_master_path'] and f.get('sha256')==w['sha256'] and f.get('bytes')==w['bytes']];file_match='MATCHED_METADATA_ONLY' if len(matches)==1 and fname=='PASS' else 'BLOCKED'
    else:
        w=None;b=budget(c,simulated_samples,offset);fname='NOT_RUN';file_match='NOT_RUN';mode='SIMULATION'
    return dict(document_id='VINI-MOT-AUD-DURATION-REPORT-001',version='1.0',audio_id=record['audio_id'],cue_id=c['cue_id'],mode=mode,**b,measurement=w,filename_status=fname,index_file_match=file_match,rights_preflight='BLOCKED',speech_alignment='NOT_RUN',listening_qc='NOT_RUN',actual_audio_enabled=False,release_gate='BLOCKED',note='Timing only. No actual mix, playback, rights or release approval. Do not upload private audio or proof.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('cue_id');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--simulate-seconds');g.add_argument('--authorized-wav',type=Path);p.add_argument('--offset-samples',type=int,default=0);args=p.parse_args()
    try:
        # Use validated immutable pilot context, not a caller-supplied cue or index.
        import importlib.util
        s=importlib.util.spec_from_file_location('sync10',DIR/'sample-audio-motion-sync.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);ctx=m.context();c=next(x for x in ctx['cues'] if x['cue_id']==args.cue_id);r=ctx['audio'][c['cue']['audio_id']]
        print(json.dumps(report(c,r,simulated_samples=samples(args.simulate_seconds) if args.simulate_seconds is not None else None,offset=args.offset_samples,wav_path=args.authorized_wav),ensure_ascii=False,indent=2))
    except (ValueError,KeyError,StopIteration,OSError,wave.Error) as e:
        print(json.dumps({'status':'FAIL','error':str(e),'release_gate':'BLOCKED'}));raise SystemExit(1)
