"""Read-only validation of STEP 13 planning snapshot. python3 validate-audio-index.py REPO_ROOT"""
import sys, json, hashlib
from pathlib import Path
from collections import Counter

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text(encoding="utf-8"))
def require(ok, msg):
    if not ok: raise ValueError(msg)
def main(root):
    base=root/"05-audio"; idx=read(base/"audio-asset-index.json"); link=read(base/"visual-audio-link-index.json"); vis=root/idx["visual_source"]["repository_path"]
    require(sha(vis)==idx["visual_source"]["sha256"],"visual index hash mismatch")
    v=read(vis)["assets"]; vd={a["id"]:a for a in v}; require(len(v)==len(vd)==282,"visual count")
    for a in v: require(sha(root/a["repository_path"])==a["sha256"],"PNG hash mismatch: "+a["id"])
    for p,h in idx["source_registers"].items(): require(sha(base/p)==h,"source changed: "+p)
    rr=idx["records"]; ids={a["audio_id"]:a for a in rr}; require(len(rr)==len(ids)==404,"audio count/duplicates")
    require(Counter(a["category"] for a in rr)=={"voice":24,"narration":34,"pronunciation":324,"sfx":16,"music":6},"category counts")
    require(len({a["planned_master_path"] for a in rr})==404,"master path duplicates")
    for a in rr:
        require(set(a.get("related_visual_assets",[]))<=vd.keys(),"missing visual: "+a["audio_id"])
        require(a["status"]=="Planned" and a["license_status"]=="Pending" and not a["files"] and a["rights_reference"] is None and a["release_gate"]=="BLOCKED","snapshot status changed: "+a["audio_id"])
    source_records={}
    for p in idx["source_registers"]:
        if p not in {"01-voice-library/voice-sample-register.json","02-narration/narration-register.json","03-pronunciation/pronunciation-register.json","04-sound-effects/sound-effects-register.json","05-background-music/music-register.json"}: continue
        d=read(base/p); records=d.get("records") or [a for g in d["projects"] for a in g["records"]]
        for a in records:
            require(a["audio_id"] not in source_records,"source duplicate")
            source_records[a["audio_id"]]=a
    require(set(source_records)==set(ids),"source IDs mismatch")
    for i,a in source_records.items():
        for k in ("audio_id","category","transcript","voice_id","language","related_visual_assets","planned_master_filename","version","status","license_status","rights_reference","files"):
            require(a.get(k)==ids[i].get(k),"source mismatch: "+i+" "+k)
    ll=link["visual_links"]; require(len(ll)==282 and {a["visual_asset_id"] for a in ll}==set(vd),"visual link inventory")
    require(sum(bool(a["pronunciation_audio_ids"]) for a in ll)==253,"pronunciation mapping count")
    for a in ll:
        vid=a["visual_asset_id"];require(a["visual_sha256"]==vd[vid]["sha256"],"link hash mismatch")
        for lang,i in a["pronunciation_audio_ids"].items(): require(i in ids and ids[i]["category"]=="pronunciation" and ids[i]["language"]==lang and vid in ids[i]["related_visual_assets"],"bad pronunciation link")
        require(set(a["context_audio_ids"])=={r["audio_id"] for r in rr if r["category"]!="pronunciation" and vid in r.get("related_visual_assets",[])},"bad context link")
    require(len(link["event_map"])==22 and len({e["event_key"] for e in link["event_map"]})==22,"event count")
    for e in link["event_map"]: require(ids[e["audio_id"]]["event_key"]==e["event_key"],"event mismatch")
    print(json.dumps({"status":"PASS","audio_ids":404,"visual_assets":282,"pronunciation_visuals":253,"release_gate":"BLOCKED","scope":"planning snapshot only"},indent=2))
if __name__=="__main__":
    try: main(Path(sys.argv[1]).resolve())
    except Exception as e: print("FAIL:",e,file=sys.stderr);sys.exit(1)
