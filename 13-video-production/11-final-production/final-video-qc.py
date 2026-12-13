#!/usr/bin/env python3
"""Independent QC of actual video bytes. Never authorizes release."""
import argparse,hashlib,json,math,pathlib,re,subprocess
from fractions import Fraction
import numpy as np

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(args):return subprocess.run(args,check=True,capture_output=True)
def probe(p):return json.loads(run(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(p)]).stdout)
def decode(p):return np.frombuffer(run(['ffmpeg','-v','error','-xerror','-i',str(p),'-map','0:a:0','-ac','1','-ar','48000','-f','f32le','-']).stdout,dtype='<f4')
def db(x):return float(20*np.log10(max(float(x),1e-12)))
def envelope(a):
 n=len(a)//480;return np.sqrt(np.mean(a[:n*480].reshape(n,480).astype('float64')**2,axis=1))
def alignment(ref,actual):
 # Compare 10 ms energy envelopes around six original narration onset regions; not phonetic/visual review.
 x,y=envelope(ref),envelope(actual);result=[]
 for t in [.4,5.4,12.5,22.4,32.3,40.2]:
  lo=max(20,round((t-.2)*100));hi=min(len(x)-20,len(y)-20,round((t+1.25)*100));v=x[lo:hi];scores=[]
  for k in range(-20,21):
   w=y[lo+k:hi+k];den=np.linalg.norm(v)*np.linalg.norm(w);scores.append(float(v@w/den) if den else 0.)
  best=int(np.argmax(scores));result.append({'around_seconds':t,'lag_ms':(best-20)*10,'similarity':scores[best]})
 return result

def main():
 p=argparse.ArgumentParser();p.add_argument('video',type=pathlib.Path);p.add_argument('--master',type=pathlib.Path);p.add_argument('--evidence',type=pathlib.Path);p.add_argument('--report',required=True,type=pathlib.Path);a=p.parse_args();video=a.video
 d=probe(video);v=next(s for s in d['streams'] if s['codec_type']=='video');au=next(s for s in d['streams'] if s['codec_type']=='audio');n=int(v['nb_read_frames']);rate=Fraction(v['avg_frame_rate']);tb=Fraction(v['time_base']);pts=json.loads(run(['ffprobe','-v','error','-select_streams','v:0','-show_frames','-show_entries','frame=best_effort_timestamp','-of','json',str(video)]).stdout)['frames'];times=[int(f['best_effort_timestamp'])*tb for f in pts];grid=n==1350 and len(times)==1350 and all(abs(t-Fraction(i,30))<=tb/2 for i,t in enumerate(times));dur=float(d['format'].get('duration',float(times[-1]+Fraction(1,30))))
 run(['ffmpeg','-v','error','-xerror','-i',str(video),'-map','0:v:0','-map','0:a:0','-f','null','-']);audio=decode(video);peak=db(np.max(np.abs(audio)));pause=db(np.max(np.abs(audio[int(35.5*48000):int(39.5*48000)])))
 log=run(['ffmpeg','-hide_banner','-i',str(video),'-vn','-af','loudnorm=I=-16:TP=-2:LRA=11:print_format=json','-f','null','-']).stderr.decode();m=re.search(r'\{\s*"input_i".*?\}',log,re.S);loud=json.loads(m.group()) if m else {};lufs=float(loud.get('input_i','nan'));tp=float(loud.get('input_tp','nan'))
 evid=json.loads(a.evidence.read_text()) if a.evidence else {};binding=bool(evid and evid.get('video_sha256')==sha(video) and a.master and evid.get('master_sha256')==sha(a.master) and evid.get('release_authorized') is False)
 al=alignment(decode(a.master),audio) if a.master else [];av=bool(binding and al and all(abs(r['lag_ms'])<=20 and r['similarity']>=.95 for r in al) and grid and abs(len(audio)/48000-45)<=.05)
 checks={'decode':True,'resolution':v['width']==1920 and v['height']==1080,'exact_frame_count':n==1350,'rate_30':rate==30,'pts_grid_30':grid,'duration':abs(dur-45)<=.05,'audio_48k_mono':au.get('sample_rate')=='48000' and au.get('channels')==1,'pause_center':pause<=-50,'audio_sample_peak':peak<=-2,'loudness_target':math.isfinite(lufs) and abs(lufs+16)<=1,'true_peak_target':math.isfinite(tp) and tp<=-2,'source_binding':binding,'audio_envelope_alignment':av}
 out={'project':'TEST-006','step':12,'kind':'INDEPENDENT_VIDEO_QC','video_sha256':sha(video),'bytes':video.stat().st_size,'filename':video.name,'encoded_frames':n,'fps':str(rate),'pts_grid_exact_within_half_tick':grid,'duration_seconds':dur,'resolution':[v['width'],v['height']],'video_codec':v['codec_name'],'audio_codec':au['codec_name'],'audio_decoded_seconds':len(audio)/48000,'audio_sample_peak_dbfs':peak,'pause_center_peak_dbfs':pause,'integrated_lufs':lufs if math.isfinite(lufs) else None,'true_peak_dbtp':tp if math.isfinite(tp) else None,'alignment_windows':al,'checks':checks,'technical_frame_status':'PASS' if all(checks[k] for k in ['decode','resolution','exact_frame_count','rate_30','pts_grid_30','duration']) else 'REVIEW','mode':evid.get('mode','UNKNOWN'),'visual_status':evid.get('visual_status','UNKNOWN'),'render_evidence_sha256':sha(a.evidence) if a.evidence else None,'master_sha256':sha(a.master) if a.master else None,'production_acceptance':'PENDING','release_authorized':False,'limitations':['Audio envelope lag is not phonetic or perceptual A/V alignment.','Loudness measured by FFmpeg; operator mastering and readability review pending.','Rights, original character and actual speech are not proven by hashes.']}
 with a.report.open('x') as f:json.dump(out,f,indent=2,allow_nan=False)
 print(json.dumps(out,indent=2,allow_nan=False))
if __name__=='__main__':main()
