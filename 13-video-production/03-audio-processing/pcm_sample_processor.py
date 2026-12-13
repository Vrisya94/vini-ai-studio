"""Bounded PCM transforms for original synthetic fixtures, no network."""
import math, json, subprocess, wave
from pathlib import Path
import numpy as np
CFG=json.loads(Path(__file__).with_name('audio-processing-config.json').read_text())
def require(ok,msg):
    if not ok: raise ValueError(msg)
def db(a): return 20*math.log10(float(a)) if a>0 else None
def peak(x): return float(np.max(np.abs(x))) if x.size else 0.0
def valid(x):
    require(x.ndim==2 and x.shape[1] in (1,2) and x.shape[0]>0 and np.isfinite(x).all(),'invalid PCM array')
def ffmpeg(args,raw=None):
    p=subprocess.run(['ffmpeg','-nostdin','-v','error','-xerror','-protocol_whitelist','file,pipe',*args],input=raw,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=CFG['max_subprocess_seconds'])
    require(p.returncode==0,'FFmpeg failed: '+p.stderr.decode(errors='replace')[:300]); return p.stdout

def decode(p,report):
    rate=report['sample_rate']; ch=report['channels']; n=report['decoded_sample_frames']
    require(0<n<=rate*CFG['max_source_seconds'],'processing duration limit')
    raw=ffmpeg(['-f',report['format'].lower(),'-i',str(Path(p).resolve()),'-map','0:a:0','-t','31','-c:a','pcm_s32le','-f','s32le','pipe:1'])
    require(len(raw)==n*ch*4,'decoded frame count mismatch')
    x=np.frombuffer(raw,dtype='<i4').reshape(-1,ch).astype(np.float64)/2147483648.; valid(x);return x

def trim(x,bounds):
    valid(x); n=len(x); a,b=(0,n) if bounds is None else bounds
    require(type(a) is int and type(b) is int and 0<=a<b<=n,'invalid trim range')
    threshold=10**(CFG['silence_threshold_dbfs']/20)
    require(peak(x[:a])<=threshold and peak(x[b:])<=threshold,'trim would remove signal above silence threshold')
    return x[a:b],{'start_sample':a,'end_sample_exclusive':b,'removed_leading_samples':a,'removed_trailing_samples':n-b,'threshold_dbfs':CFG['silence_threshold_dbfs'],'automatic_trim':False}

def channel_convert(x,target):
    valid(x); ch=x.shape[1]; require(type(target) is int and target in (1,2),'invalid channel target')
    require(not(ch==1 and target==2),'artificial upmix prohibited')
    if ch==target: return x,{'method':'identity','input_channels':ch,'output_channels':target,'peak_ratio':1.0}
    y=x.mean(axis=1,keepdims=True); ratio=peak(y)/peak(x) if peak(x) else 0
    require(ratio>=CFG['downmix_min_peak_ratio'],'downmix cancellation; review stereo source')
    return y,{'method':'equal-weight stereo average','input_channels':ch,'output_channels':target,'peak_ratio':ratio}

def resample(x,rate):
    valid(x); dest=CFG['sample_rate']; n=len(x); ch=x.shape[1]; expected=(n*dest+rate//2)//rate
    require(expected>0,'zero expected samples')
    if rate==dest: y=x
    else:
        raw=ffmpeg(['-f','f64le','-ar',str(rate),'-ac',str(ch),'-i','pipe:0','-af','aresample=48000:resampler=swr:filter_size=32:phase_shift=10:exact_rational=1','-c:a','pcm_f64le','-f','f64le','pipe:1'],np.ascontiguousarray(x,dtype='<f8').tobytes())
        require(len(raw)%(8*ch)==0,'resample alignment'); y=np.frombuffer(raw,dtype='<f8').reshape(-1,ch)
    valid(y); require(abs(len(y)-expected)<=CFG['resample_count_tolerance'],'resample sample count outside tolerance')
    return y,{'input_rate':rate,'output_rate':dest,'expected_nearest_samples':expected,'actual_samples':len(y),'delta_samples':len(y)-expected,'method':'identity' if rate==dest else 'FFmpeg swresample','time_stretch':False}

def adjust_level(x,mode,target):
    valid(x); require(mode in ('reduce_only','normalize_peak'),'invalid gain mode');require(type(target) in (int,float) and math.isfinite(target) and -30<=target<=-3,'invalid peak target')
    p=peak(x); require(p>0,'silent source'); desired=target-db(p); applied=min(0,desired) if mode=='reduce_only' else desired
    require(applied<=CFG['max_gain_db']+1e-9,'requested boost exceeds limit; review source')
    y=x*10**(applied/20); require(peak(y)<=10**(target/20)+1e-12 and peak(y)<1,'peak adjustment failed')
    return y,{'mode':mode,'input_peak_dbfs':db(p),'target_peak_dbfs':target,'applied_gain_db':applied,'output_peak_dbfs':db(peak(y)),'limiter':False,'compression':False}

def write_pcm24(path,x,rate=48000):
    valid(x); require(rate==48000 and peak(x)<1,'PCM writer requires 48 kHz and headroom'); vals=np.rint(x*8388608.).astype(np.int64)
    require(int(vals.min())>=-8388608 and int(vals.max())<=8388607,'quantization overflow')
    v=vals.reshape(-1).astype(np.int32); data=np.empty((len(v),3),dtype=np.uint8)
    for i in range(3): data[:,i]=(v>>(i*8))&255
    with Path(path).open('xb') as f:
        with wave.open(f,'wb') as w: w.setnchannels(x.shape[1]);w.setsampwidth(3);w.setframerate(rate);w.writeframes(data.tobytes())
    require(np.max(np.abs(vals/8388608.-x))<=.5/8388608.+1e-15,'quantization error')
    return {'quantization':'round-to-nearest, ties-to-even','dither':False,'sample_frames':len(x),'channels':x.shape[1],'payload_bytes':data.size}
