"""Offline capability observation, not external deployment approval."""
import json, platform, shutil, subprocess, sys, os
from pathlib import Path

def memory_available():
    try:
        mem=dict((l.split(':')[0],l.split(':')[1].strip()) for l in Path('/proc/meminfo').read_text().splitlines()); available=int(mem['MemAvailable'].split()[0])*1024
        # v2 cgroup: conservative minimum across current path and ancestors
        p=next(l.split(':',2)[2] for l in Path('/proc/self/cgroup').read_text().splitlines() if l.startswith('0::'))
        root=Path('/sys/fs/cgroup'); here=root/p.lstrip('/')
        if not here.exists(): here=root
        for d in [here,*here.parents]:
            if not d.is_relative_to(root): break
            if (d/'memory.max').exists():
                cap=(d/'memory.max').read_text().strip()
                if cap!='max': available=min(available,max(0,int(cap)-int((d/'memory.current').read_text())))
        return available
    except (OSError,ValueError,KeyError,StopIteration): return None

def run(args,timeout=30):
    return subprocess.run(args,check=True,capture_output=True,text=True,timeout=timeout).stdout

def probe(workspace):
    import PIL
    ff=shutil.which('ffmpeg'); fp=shutil.which('ffprobe')
    enc=run([ff,'-hide_banner','-encoders']) if ff else ''
    return {'os':platform.system(),'python':platform.python_version(),'pillow':PIL.__version__,'ffmpeg':run([ff,'-version']).splitlines()[0] if ff else None,'ffprobe':run([fp,'-version']).splitlines()[0] if fp else None,'libx264_listed':any(l.split()[1:2]==['libx264'] for l in enc.splitlines()),'aac_listed':any(l.split()[1:2]==['aac'] for l in enc.splitlines()),'disk_available_bytes':shutil.disk_usage(workspace).free,'memory_available_bytes':memory_available(),'external_cloud':'NOT_RUN','release_gate':'BLOCKED'}
if __name__=='__main__': print(json.dumps(probe(sys.argv[1] if len(sys.argv)>1 else '.'),indent=2))
