"""Bounded sequential PNG batch manager. Trusted callback only; Linux flock."""
import hashlib, json, re, shutil, tempfile, time, io, fcntl
from pathlib import Path
from PIL import Image
from runtime_capability_probe import memory_available
HERE=Path(__file__).resolve().parent
CFG=json.loads((HERE/'runtime-config.json').read_text())
def require(ok,msg):
    if not ok: raise ValueError(msg)
def digest(b):return hashlib.sha256(b).hexdigest()
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def validate(m):
    schema=json.loads((HERE/'job-manifest-schema.json').read_text())
    require(type(m) is dict and set(m)==set(schema['required']),'manifest fields')
    for k,v in schema['properties'].items():
        x=m[k]
        if 'const' in v: require(type(x)==type(v['const']) and x==v['const'],k)
        if 'enum' in v:require(x in v['enum'],k)
        if v.get('type')=='integer':require(type(x) is int and v['minimum']<=x<=v['maximum'],k)
        if 'pattern' in v:require(type(x) is str and re.fullmatch(v['pattern'],x) is not None,k)
    return m

def batches(m):
    validate(m);return [(s,min(s+m['batch_frames'],m['total_frames'])) for s in range(0,m['total_frames'],m['batch_frames'])]

def estimate(m):
    validate(m); w,h=CFG['profiles'][m['profile']]; n=m['total_frames']; png=w*h*3+65536; wav=n*1600*6+4096
    # Allowance for runtime staging, metadata and future encoding (not output guarantee).
    total=n*png+wav+128*1024**2+max(32*1024**2,n*65536)+n*2048
    return {'size':[w,h],'frames':n,'batches':len(batches(m)),'png_budget_per_frame':png,'png_budget_bytes':n*png,'wav_budget_bytes':wav,'estimated_job_bytes':total,'disk_limit_bytes':CFG['job_disk_limit_bytes'],'minimum_memory_bytes':CFG['minimum_available_memory_bytes']}

def preflight(m,workspace,existing_bytes=0,free_bytes=None,available_memory=None):
    e=estimate(m); free=shutil.disk_usage(workspace).free if free_bytes is None else free_bytes; mem=memory_available() if available_memory is None else available_memory
    require(type(existing_bytes) is int and 0<=existing_bytes<=e['estimated_job_bytes'],'existing bytes')
    require(e['estimated_job_bytes']<=CFG['job_disk_limit_bytes'],'estimated job exceeds disk ceiling')
    require(free>=e['estimated_job_bytes']-existing_bytes+CFG['disk_reserve_bytes'],'insufficient free disk')
    require(mem is not None and mem>=CFG['minimum_available_memory_bytes'],'unknown or insufficient available memory')
    return dict(e,free_bytes=free,available_memory_bytes=mem,status='PASS')

def png_record(data,size):
    require(type(data) is bytes,'callback must return bytes');require(len(data)<=size[0]*size[1]*3+65536,'PNG exceeds frame byte ceiling')
    with Image.open(io.BytesIO(data)) as im:
        require(im.format=='PNG' and im.mode=='RGB' and im.size==tuple(size),'invalid PNG format/size');im.verify()
    with Image.open(io.BytesIO(data)) as im: im.load();px=digest(im.tobytes())
    return {'bytes':len(data),'sha256':digest(data),'pixel_sha256':px}

class Job:
    def __init__(self,workspace,manifest):
        self.m=validate(manifest.copy());self.workspace=Path(workspace).resolve();require(self.workspace.is_dir(),'workspace missing');self.root=self.workspace/self.m['job_id'];self.ident={'manifest':self.m,'config_sha256':digest((HERE/'runtime-config.json').read_bytes())};self.size=CFG['profiles'][self.m['profile']];self.deadline=time.monotonic()+CFG['job_time_limit_seconds']
    def check_time(self): require(time.monotonic()<self.deadline,'job deadline exceeded')
    def verify(self):
        require(not self.root.is_symlink() and self.root.is_dir(),'invalid job root');require(not any(p.is_symlink() for p in self.root.rglob('*')),'symlink in job');require(json.loads((self.root/'job.json').read_text())==self.ident,'checkpoint identity mismatch')
        valid=[]; expected={'job.json','.lock'}
        for a,b in batches(self.m):
            name=f'batch-{a:06d}-{b:06d}';p=self.root/name
            if not p.exists():break
            expected.add(name); require(p.is_dir(),'invalid batch');rec=json.loads((p/'checkpoint.json').read_text());require(rec['identity']==self.ident and rec['range']==[a,b],'batch identity'); files=rec['frames']; require(set(files)=={f'frame-{i:06d}.png' for i in range(a,b)},'batch frame coverage');require({x.name for x in p.iterdir()}==set(files)|{'checkpoint.json'},'batch membership')
            for f,x in files.items():require(png_record((p/f).read_bytes(),self.size)==x,'checkpoint frame mismatch')
            valid.append((a,b))
        require({p.name for p in self.root.iterdir()}==expected,'unexpected file, gap or orphan partial batch');return valid
    def run(self,render,max_batches=None):
        require(max_batches is None or type(max_batches) is int and max_batches>0,'max_batches')
        require(not self.root.is_symlink(),'job symlink')
        if not self.root.exists():
            preflight(self.m,self.workspace);self.root.mkdir(mode=0o700);(self.root/'job.json').write_bytes(canonical(self.ident))
        require(self.root.is_dir() and not (self.root/'.lock').is_symlink(),'invalid lock')
        with (self.root/'.lock').open('a+b') as lock:
            fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            completed=self.verify(); used=sum(p.stat().st_size for p in self.root.rglob('*') if p.is_file());preflight(self.m,self.workspace,used)
            made=0
            for a,b in batches(self.m)[len(completed):]:
                if max_batches is not None and made>=max_batches:break
                self.check_time();temp=Path(tempfile.mkdtemp(prefix='.partial-',dir=self.root));records={}
                try:
                    for i in range(a,b):
                        self.check_time(); data=render(i);self.check_time(); rec=png_record(data,self.size);name=f'frame-{i:06d}.png'
                        require(used+len(data)<=CFG['job_disk_limit_bytes'] and shutil.disk_usage(self.root).free>=len(data)+CFG['disk_reserve_bytes'],'disk limit');(temp/name).write_bytes(data);used+=len(data);records[name]=rec
                    checkpoint=canonical({'identity':self.ident,'range':[a,b],'frames':records});require(used+len(checkpoint)<=CFG['job_disk_limit_bytes'] and shutil.disk_usage(self.root).free>=len(checkpoint)+CFG['disk_reserve_bytes'],'checkpoint disk limit');(temp/'checkpoint.json').write_bytes(checkpoint);used+=len(checkpoint);self.check_time();temp.rename(self.root/f'batch-{a:06d}-{b:06d}');made+=1
                finally:
                    if temp.exists():shutil.rmtree(temp)
            done=self.verify();return {'completed_batches':len(done),'total_batches':len(batches(self.m)),'completed_frames':sum(b-a for a,b in done),'new_batches':made,'release_gate':'BLOCKED'}
