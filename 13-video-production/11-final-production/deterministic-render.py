#!/usr/bin/env python3
"""Indexed TEST-006 draft; authorized runtime only. Never publishes."""
import argparse,base64,hashlib,json,os,pathlib,shutil,subprocess,tempfile
from playwright.sync_api import sync_playwright
HERE=pathlib.Path(__file__).resolve().parent
N=1350
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,o): p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',required=True,type=pathlib.Path);p.add_argument('--repository',type=pathlib.Path);p.add_argument('--chromium');p.add_argument('--manifest',type=pathlib.Path);p.add_argument('--qc',type=pathlib.Path);p.add_argument('--master',type=pathlib.Path);p.add_argument('--authorized-private',action='store_true');a=p.parse_args()
 if not shutil.which('ffmpeg') or not shutil.which('ffprobe'):p.error('ffmpeg and ffprobe required on runtime')
 if any([a.manifest,a.qc,a.master]) and not all([a.manifest,a.qc,a.master]):p.error('All three STEP 10/8 inputs required')
 out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
 with tempfile.TemporaryDirectory(prefix='vini12-') as temp,sync_playwright() as pw:
  td=pathlib.Path(temp);frames=td/'frames';frames.mkdir();cache=td/'cache';cache.mkdir()
  b=pw.chromium.launch(headless=True,executable_path=a.chromium,args=['--disable-dev-shm-usage']);page=b.new_page();page.route('https://vini-render.invalid/**',lambda r:r.fulfill(status=200,content_type='text/html',body='<canvas id="c"></canvas>'));page.set_content('<canvas id="c"></canvas>');page.expose_function('nativeSha12',lambda x:list(hashlib.sha256(base64.b64decode(x)).digest()));page.evaluate("if(!crypto.subtle)Object.defineProperty(crypto,'subtle',{value:{digest:async(alg,b)=>{if(alg!=='SHA-256')throw Error('Unsupported hash');const a=new Uint8Array(b);let s='';for(let i=0;i<a.length;i+=32768)s+=String.fromCharCode(...a.subarray(i,i+32768));return Uint8Array.from(await nativeSha12(btoa(s))).buffer}}})");page.add_script_tag(path=str(HERE/'upstream-engines.js'));page.add_script_tag(path=str(HERE/'render11-engine.js'))
  page.evaluate('''async data=>{let v;if(data){v={m:data.m,q:data.q,master:Uint8Array.from(atob(data.wav),c=>c.charCodeAt(0)).buffer};}else v=await Render11.fixture();window.input12=await Render11.validate(v.m,v.q,v.master,!!data?.authorized);window.images12=new Map();}''',{'m':json.loads(a.manifest.read_text()),'q':json.loads(a.qc.read_text()),'wav':base64.b64encode(a.master.read_bytes()).decode(),'authorized':a.authorized_private} if a.manifest else None)
  inv=page.evaluate('Comp10.P.assets');found=[];rejected=[]
  if a.repository:
   root=a.repository.resolve()
   for asset in inv:
    f=root/asset['repository_path']
    if not f.is_file():continue
    if sha(f)!=asset['sha256']:rejected.append(asset['asset_id']);continue
    page.evaluate('''async ({id,png})=>{const raw=Uint8Array.from(atob(png),c=>c.charCodeAt(0));const a=await Comp10.verifyAsset(raw.buffer);if(a.asset_id!==id)throw Error('asset mismatch');images12.set(id,await createImageBitmap(new Blob([raw],{type:'image/png'})));}''',{'id':asset['asset_id'],'png':base64.b64encode(f.read_bytes()).decode()});found.append(asset['asset_id'])
  page.evaluate('window.m12=Comp10.withAssets(input12.m,[...images12.keys()]);window.keys12=new Map();')
  master=out/'mixed-master.wav';master.write_bytes(base64.b64decode(page.evaluate('''()=>{const a=new Uint8Array(input12.master);let s='';for(let i=0;i<a.length;i+=32768)s+=String.fromCharCode(...a.subarray(i,i+32768));return btoa(s)}''')))
  sequence=[];hashes={}
  for start in range(0,N,60):
   rows=page.evaluate('''({start,end})=>{const result=[];for(let i=start;i<end;i++){const f=Comp10.frameState(m12,i),key=JSON.stringify([f.s.scene_id,f.layers.map(l=>l.opacity),f.cue?.text||null,f.pause,f.fade]);let k=keys12.get(key),png=null;if(k===undefined){k=keys12.size;keys12.set(key,k);Comp10.draw(document.querySelector('#c'),m12,i,images12,{subtitles:true});png=document.querySelector('#c').toDataURL('image/png').split(',')[1];}result.push({i,k,png});}return result;}''',{'start':start,'end':min(N,start+60)})
   for r in rows:
    src=cache/f"{r['k']:04}.png"
    if r['png'] is not None:src.write_bytes(base64.b64decode(r['png']));hashes[r['k']]=sha(src)
    os.link(src,frames/f"{r['i']:04}.png");sequence.append({'frame_index':r['i'],'start_sample':r['i']*1600,'end_sample':(r['i']+1)*1600,'png_sha256':hashes[r['k']]})
   print(f'Frames prepared: {len(sequence)}/{N}',flush=True)
  m=page.evaluate('m12');source=page.evaluate('({manifest:input12.source_manifest_sha256,qc:input12.source_qc_sha256,master:input12.master_sha256})');b.close()
  assert len(sequence)==N and sha(master)==source['master']
  for i in [0,150,360,660,1110,1200,1349]:shutil.copyfile(frames/f'{i:04}.png',out/f'frame-{i:04}.png')
  write(out/'composition-manifest.json',m);write(out/'frame-sequence.json',sequence)
  target=out/'TEST-006-exact-draft.mp4'
  subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-n','-framerate','30','-start_number','0','-i',str(frames/'%04d.png'),'-i',str(master),'-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','ultrafast','-crf','19','-pix_fmt','yuv420p','-threads','2','-r','30','-fps_mode','cfr','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',str(target)],check=True)
  write(out/'render-evidence.json',{'project':'TEST-006','step':12,'mode':m['mode'],'method':'INDEXED_COMPOSITION_CANVAS_TO_CFR','frame_count_prepared':len(sequence),'unique_visible_states':len(hashes),'frame_sequence_sha256':sha(out/'frame-sequence.json'),'composition_manifest_sha256':sha(out/'composition-manifest.json'),'upstream_canonical_hashes':source,'master_sha256':sha(master),'video_sha256':sha(target),'visual_status':m['visual_status'],'verified_assets':found,'rejected_assets':rejected,'mouth_render':'STATIC_FALLBACK','release_authorized':False})
  print('MP4 encoded; independent QC required',flush=True)
if __name__=='__main__':main()
