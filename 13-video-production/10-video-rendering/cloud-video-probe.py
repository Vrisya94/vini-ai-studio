#!/usr/bin/env python3
"""Optional authorized cloud runtime only. No upload/network/install; read-only probe and optional derivative MP4."""
import argparse, hashlib, json, shutil, subprocess, pathlib, sys

def call(args):
    return subprocess.check_output(args, stderr=subprocess.PIPE, text=True)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return h.hexdigest()
def probe(p):
    data=json.loads(call(['ffprobe','-v','error','-count_frames','-show_format','-show_streams','-of','json',str(p)]))
    v=next((s for s in data['streams'] if s['codec_type']=='video'),{});a=next((s for s in data['streams'] if s['codec_type']=='audio'),{})
    dur=data['format'].get('duration'); dur=float(dur) if dur and dur!='N/A' else None
    frames=v.get('nb_read_frames'); n=int(frames) if frames and frames.isdigit() else None
    duration_method='format metadata'
    if dur is None:
        packets=json.loads(call(['ffprobe','-v','error','-show_packets','-show_entries','packet=pts_time,duration_time','-of','json',str(p)]))['packets']
        ends=[float(x['pts_time'])+float(x.get('duration_time','0')) for x in packets if x.get('pts_time','N/A')!='N/A' and x.get('duration_time','0')!='N/A']
        dur=max(ends) if ends else None;duration_method='last packet end estimate' 
    # Decode all tracks; fail if damaged.
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-map','0:v:0','-map','0:a:0','-f','null','-'],check=True,stdout=subprocess.DEVNULL)
    # Exclude edges to allow codec delay. Measure center of protected pause.
    import re
    log=subprocess.run(['ffmpeg','-hide_banner','-ss','35.5','-t','4','-i',str(p),'-vn','-af','volumedetect','-f','null','-'],capture_output=True,text=True,check=True).stderr
    match=re.search(r'max_volume: ([-\d.]+) dB',log); peak=float(match.group(1)) if match else None
    return {'filename':p.name,'sha256':sha(p),'bytes':p.stat().st_size,'format':data['format'].get('format_name'),'duration_seconds':dur,'duration_method':duration_method,'video_codec':v.get('codec_name'),'audio_codec':a.get('codec_name'),'width':v.get('width'),'height':v.get('height'),'avg_frame_rate':v.get('avg_frame_rate'),'encoded_frames':n,'audio_sample_rate':a.get('sample_rate'),'audio_channels':a.get('channels'),'decode_pass':True,'pause_center_peak_dbfs':peak,'pause_center_pass':peak is not None and peak<=-50,'duration_pass':dur is not None and abs(dur-45)<=1,'resolution_pass':v.get('width')==1920 and v.get('height')==1080,'exact_1350_frames':n==1350,'av_sync':'PENDING_OPERATOR_REVIEW','release_authorized':False}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('video',nargs='?',type=pathlib.Path);ap.add_argument('--convert-mp4',type=pathlib.Path);ap.add_argument('--report',type=pathlib.Path);args=ap.parse_args()
    cap={'ffmpeg':bool(shutil.which('ffmpeg')),'ffprobe':bool(shutil.which('ffprobe')),'cloud_connected':False}
    if cap['ffmpeg']:
        e=call(['ffmpeg','-hide_banner','-encoders']);cap.update(h264_libx264='libx264 ' in e,aac=' aac ' in e,webm_vp9='libvpx-vp9 ' in e)
    out={'capability':cap,'release_authorized':False}
    if args.video:
        if not all(cap[k] for k in ('ffmpeg','ffprobe')): raise SystemExit('ffmpeg/ffprobe unavailable')
        out['input']=probe(args.video.resolve())
        if args.convert_mp4:
            target=args.convert_mp4.resolve();source=args.video.resolve()
            if target==source or target.exists() or target.suffix.lower()!='.mp4':raise SystemExit('New .mp4 path required; no overwrite')
            if not cap['h264_libx264'] or not cap['aac']:raise SystemExit('H.264/AAC unavailable')
            subprocess.run(['ffmpeg','-v','error','-n','-i',str(source),'-map','0:v:0','-map','0:a:0','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',str(target)],check=True)
            out['derivative']=probe(target);out['derivative']['parent_sha256']=out['input']['sha256']
    s=json.dumps(out,indent=2)+'\n';print(s)
    if args.report:
        with args.report.open('x') as f:f.write(s)
if __name__=='__main__':main()
