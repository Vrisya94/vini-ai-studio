#!/usr/bin/env python3
"""Archive a verified draft, never release. Authorized runtime only."""
import argparse,hashlib,json,pathlib,zipfile

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('folder',type=pathlib.Path);p.add_argument('output',type=pathlib.Path);a=p.parse_args();d=a.folder.resolve();out=a.output.resolve()
 if out.exists() or d in out.parents: p.error('Use new ZIP path outside source folder')
 names=['TEST-006-exact-draft.mp4','mixed-master.wav','composition-manifest.json','frame-sequence.json','render-evidence.json','independent-qc.json']+[f'frame-{i:04}.png' for i in [0,150,360,660,1110,1200,1349]]
 r=json.loads((d/'independent-qc.json').read_text());e=json.loads((d/'render-evidence.json').read_text());seq=json.loads((d/'frame-sequence.json').read_text());m=json.loads((d/'composition-manifest.json').read_text())
 assert all(x.get('project')=='TEST-006' and x.get('release_authorized') is False for x in [r,e,m]);assert r['video_sha256']==e['video_sha256']==sha(d/names[0]);assert r['master_sha256']==e['master_sha256']==sha(d/names[1]);assert r['render_evidence_sha256']==sha(d/names[4]);assert e['frame_sequence_sha256']==sha(d/names[3]);assert e['composition_manifest_sha256']==sha(d/names[2]);assert len(seq)==1350 and all(x['frame_index']==i and x['start_sample']==i*1600 and x['end_sample']==(i+1)*1600 for i,x in enumerate(seq))
 for i in [0,150,360,660,1110,1200,1349]:assert sha(d/f'frame-{i:04}.png')==seq[i]['png_sha256']
 manifest={'project':'TEST-006','step':12,'package_type':'PRIVATE_DRAFT_EVIDENCE','production_acceptance':'PENDING','release_authorized':False,'technical_frame_status':r['technical_frame_status'],'mode':e['mode'],'files':[{'path':n,'bytes':(d/n).stat().st_size,'sha256':sha(d/n)} for n in names]}
 with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for n in names:z.write(d/n,n)
  z.writestr('archive-manifest.json',json.dumps(manifest,indent=2)+'\n')
 with zipfile.ZipFile(out) as z:assert z.testzip() is None;assert all(hashlib.sha256(z.read(x['path'])).hexdigest()==x['sha256'] for x in manifest['files'])
 print(f'PASS draft archive: {out}')
if __name__=='__main__':main()
