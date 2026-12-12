"""Offline staging from pinned, extracted v4 distributions. No network."""
import hashlib,json,shutil,subprocess,sys,tempfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
R='12-animation-system/release-v4/'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def require(ok,msg):
    if not ok: raise ValueError(msg)
def read(p): return json.loads(p.read_text(encoding='utf8'))
def check_tree(root,edition):
    root=Path(root).resolve(); pin=read(HERE/'runtime-source-snapshot.json')['distribution_archives'][edition]
    mp=root/'package-manifest.json'; require(mp.is_file() and not mp.is_symlink() and sha(mp)==pin['verifier']['manifest_sha256'],'unpinned manifest')
    m=read(mp); require(m['edition']==edition,'wrong edition')
    actual=set()
    for p in root.rglob('*'):
        require(not p.is_symlink(),'symlink in input')
        if p.is_file():actual.add(p.relative_to(root).as_posix())
    require(actual==set(m['files'])|{'package-manifest.json'},'membership mismatch')
    for rel,x in m['files'].items():
        p=root/rel;require(p.resolve().is_relative_to(root) and p.stat().st_size==x['bytes'] and sha(p)==x['sha256'],'source mismatch: '+rel)
    return m

def stage(source,destination,asset_root=None):
    source=Path(source).resolve(); dest=Path(destination).resolve(); require(dest.parent.is_dir() and not dest.exists(),'destination must be new')
    edition=read(source/'package-manifest.json')['edition'];require(edition in ('full-master','cloud-lite'),'unsupported edition');m=check_tree(source,edition)
    roots=[source]; assets=None
    if edition=='cloud-lite':
        require(asset_root is not None,'Lite requires verified PNG source'); assets=Path(asset_root).resolve();roots.append(assets)
        # This version deliberately accepts only pinned Full Master as PNG source.
        check_tree(assets,'full-master')
    else: require(asset_root is None,'unexpected asset root')
    require(all(not dest.is_relative_to(x) and not x.is_relative_to(dest) for x in roots),'overlapping destination')
    cfg=read(HERE/'runtime-config.json'); size=sum(x['bytes'] for x in m['files'].values())
    if assets: size+=sum(x['bytes'] for x in read(assets/'10-asset-index/master-asset-index.json')['assets'])
    size+=2*1024*1024 # manifest and small filesystem overhead allowance
    require(size<=cfg['job_disk_limit_bytes'] and shutil.disk_usage(dest.parent).free>=size+cfg['disk_reserve_bytes'],'insufficient staging disk')
    with tempfile.TemporaryDirectory(prefix='.vini-stage02-',dir=dest.parent) as tmp:
        target=Path(tmp)/'runtime'
        if assets:
            result=subprocess.run([sys.executable,'-B',str(source/R/'assemble_runtime.py'),str(source),str(assets),str(target)],check=True,capture_output=True,text=True,timeout=cfg['max_subprocess_seconds'])
        else:
            shutil.copytree(source,target)
        result=subprocess.run([sys.executable,'-B',str(target/R/'package_verifier.py'),str(target)],check=True,capture_output=True,text=True,timeout=cfg['max_subprocess_seconds'])
        report=json.loads(result.stdout);require(report['status']=='PASS' and report['original_png_verified']==282,'runtime validation failed')
        require(not dest.exists(),'destination exists');target.rename(dest)
    return report
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('destination');p.add_argument('--asset-root');a=p.parse_args();print(json.dumps(stage(a.source,a.destination,a.asset_root),indent=2))
