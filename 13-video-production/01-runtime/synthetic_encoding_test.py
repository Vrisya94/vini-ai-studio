"""2-second synthetic test pattern + quiet tone; never production narration."""
import hashlib,json,subprocess,shutil,time,tempfile
from pathlib import Path
from runtime_capability_probe import probe
from runtime_jobs import CFG,require

def encoding_test(destination):
    dest=Path(destination).resolve();require(dest.parent.is_dir() and not dest.exists(),'new output required');p=probe(dest.parent);require(p['libx264_listed'] and p['aac_listed'] and p['ffprobe'],'encoder missing');require(p['disk_available_bytes']>=CFG['disk_reserve_bytes']+32*1024**2 and p['memory_available_bytes'] is not None and p['memory_available_bytes']>=CFG['minimum_available_memory_bytes'],'preflight failed')
    ff=shutil.which('ffmpeg');fp=shutil.which('ffprobe');start=time.monotonic()
    def run(a):return subprocess.run(a,check=True,capture_output=True,timeout=CFG['max_subprocess_seconds'])
    with tempfile.TemporaryDirectory(prefix='.vini-encode-',dir=dest.parent) as tmp:
        file=Path(tmp)/'fixture.mp4'
        run([ff,'-nostdin','-v','error','-f','lavfi','-i','testsrc2=size=960x540:rate=30:duration=2','-f','lavfi','-i','sine=frequency=440:sample_rate=48000:duration=2','-af','volume=0.05','-ac','2','-c:v','libx264','-threads','2','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-t','2',str(file)])
        meta=json.loads(run([fp,'-v','error','-count_frames','-show_streams','-show_format','-of','json',str(file)]).stdout);v=[s for s in meta['streams'] if s['codec_type']=='video'];a=[s for s in meta['streams'] if s['codec_type']=='audio'];require(len(v)==len(a)==1,'stream count');v=v[0];a=a[0];require(v['codec_name']=='h264' and v['pix_fmt']=='yuv420p' and (v['width'],v['height'])==(960,540) and v['avg_frame_rate']=='30/1' and int(v['nb_read_frames'])==60,'video validation');require(a['codec_name']=='aac' and a['sample_rate']=='48000' and a['channels']==2,'audio validation');require(abs(float(meta['format']['duration'])-2)<.04,'duration validation')
        run([ff,'-nostdin','-v','error','-xerror','-i',str(file),'-map','0:v:0','-map','0:a:0','-f','null','-']); raw=run([ff,'-nostdin','-v','error','-i',str(file),'-map','0:a:0','-f','s16le','-acodec','pcm_s16le','-']).stdout;require(len(raw)%4==0 and abs(len(raw)//4-96000)<=1024,'decoded AAC sample count');require(any(raw),'decoded audio is empty/silent');data=file.read_bytes();require(len(data)<=32*1024**2,'fixture size limit');require(not dest.exists(),'destination exists');file.rename(dest)
    return {'status':'PASS','kind':'SYNTHETIC_NON_SPEECH_FIXTURE','video_codec':v['codec_name'],'audio_codec':a['codec_name'],'resolution':[v['width'],v['height']],'fps':v['avg_frame_rate'],'decoded_video_frames':int(v['nb_read_frames']),'duration_seconds':float(meta['format']['duration']),'audio_sample_rate':int(a['sample_rate']),'audio_channels':a['channels'],'decoded_audio_sample_frames':len(raw)//4,'nominal_audio_sample_frames':96000,'complete_decode':'PASS','bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'elapsed_seconds':round(time.monotonic()-start,3),'actual_narration':False,'release_gate':'BLOCKED'}
if __name__=='__main__':
    import sys
    print(json.dumps(encoding_test(sys.argv[1]),indent=2))
