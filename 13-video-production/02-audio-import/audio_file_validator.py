"""Bounded offline WAV/MP3 inspection. Does not write or normalize audio."""
import array, hashlib, json, math, os, subprocess, sys, wave
from pathlib import Path
CONFIG=json.loads(Path(__file__).with_name('audio-import-config.json').read_text())

def require(ok,msg):
    if not ok: raise ValueError(msg)

def sha(path):
    with Path(path).open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

def run(args):
    r=subprocess.run(args,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=CONFIG['max_subprocess_seconds'])
    require(r.returncode==0,'media probe/decode failed')
    return r.stdout

def inspect(path):
    p=Path(path); require(p.is_file() and not p.is_symlink(),'regular file required')
    ext=p.suffix.lower(); size=p.stat().st_size
    require(ext in CONFIG['allowed_source_extensions'] and 0<size<=CONFIG['max_file_bytes'],'extension/size rejected')
    digest=sha(p)
    with p.open('rb') as f: head=f.read(12)
    if ext=='.wav':
        require(head[:4]==b'RIFF' and head[8:12]==b'WAVE' and int.from_bytes(head[4:8],'little')+8==size,'invalid RIFF length/header')
    else: require(head[:3]==b'ID3' or (len(head)>=2 and head[0]==255 and head[1]&224==224),'invalid MP3 signature')
    # Explicit local protocol only; no playlist/URL or network reads.
    q=json.loads(run(['ffprobe','-v','error','-protocol_whitelist','file','-f','wav' if ext=='.wav' else 'mp3','-show_streams','-show_format','-of','json',str(p.resolve())]))
    streams=q['streams']; require(len(streams)==1 and streams[0]['codec_type']=='audio','one audio stream required')
    s=streams[0]; codec=s['codec_name']; rate=int(s['sample_rate']); channels=int(s['channels']); dur=float(s.get('duration',q['format'].get('duration','nan')))
    require(rate in CONFIG['allowed_sample_rates'] and channels in (1,2) and math.isfinite(dur) and 0<dur<=120,'rate/channels/duration rejected')
    bits=None; exact=None
    if ext=='.wav':
        require(codec in ('pcm_u8','pcm_s16le','pcm_s24le','pcm_s32le'),'integer PCM required')
        with wave.open(str(p),'rb') as w:
            bits=w.getsampwidth()*8; exact=w.getnframes(); require(w.getcomptype()=='NONE' and w.getframerate()==rate and w.getnchannels()==channels and 0<exact<=rate*120,'WAV header mismatch')
            require(len(w.readframes(exact))==exact*channels*(bits//8),'truncated PCM data')
    else: require(codec=='mp3','MP3 codec required')
    raw=run(['ffmpeg','-nostdin','-v','error','-xerror','-protocol_whitelist','file','-f','wav' if ext=='.wav' else 'mp3','-i',str(p.resolve()),'-map','0:a:0','-t','121','-c:a','pcm_s32le','-f','s32le','pipe:1'])
    require(len(raw)>0 and len(raw)%(4*channels)==0,'decoded sample alignment')
    samples=len(raw)//(4*channels); require(samples<=rate*120 and (exact is None or exact==samples),'decoded count mismatch')
    vals=array.array('i'); vals.frombytes(raw)
    if sys.byteorder!='little': vals.byteswap()
    peak=max(abs(min(vals)),abs(max(vals))); threshold=2**31-2**(32-bits) if bits else 2**31-1
    fullscale=sum(v<=-2**31 or v>=threshold for v in vals)
    require(sha(p)==digest and p.stat().st_size==size,'source changed during inspection')
    return {'format':ext[1:].upper(),'codec':codec,'bytes':size,'sha256':digest,'sample_rate':rate,'channels':channels,'bit_depth':bits,'decoded_sample_frames':samples,'decoded_duration_seconds':samples/rate,'sample_count_basis':'exact PCM' if bits else 'decoder output; MP3 delay/padding may vary','sample_peak_dbfs':20*math.log10(peak/2**31) if peak else None,'full_scale_samples':fullscale,'silent':peak==0,'technical_decode':'PASS','listening_qc':'NOT_RUN','true_peak':'NOT_RUN','loudness':'NOT_RUN','release_gate':'BLOCKED'}

def candidate(report,asset,budget=None):
    t=asset['master_target']; reasons=[]
    if report['format']!='WAV' or report['codec']!='pcm_s24le' or report['sample_rate']!=48000 or report['channels'] not in t['allowed_channels']: reasons.append('MASTER_FORMAT')
    if report['silent'] or report['full_scale_samples']: reasons.append('SIGNAL_REVIEW')
    if asset['category'] in ('voice','narration','pronunciation') and (report['sample_peak_dbfs'] is None or report['sample_peak_dbfs']>-3): reasons.append('SPEECH_HEADROOM')
    if budget is not None and (report['sample_rate']!=48000 or report['decoded_sample_frames']>budget): reasons.append('TIMING_BUDGET')
    return {'status':'TECHNICAL_CANDIDATE' if not reasons else 'REVIEW_REQUIRED','reasons':reasons,'human_review':'REQUIRED','release_gate':'BLOCKED'}
