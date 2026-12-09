#!/usr/bin/env python3
"""Search and validate VINI AI STUDIO assets; standard library only."""
import argparse, collections, hashlib, json, re, struct, sys
from pathlib import Path, PurePosixPath
HERE=Path(__file__).resolve().parent

def load(path):
    data=json.loads(path.read_text(encoding='utf-8')); a=data['assets']
    if len(a)!=data['asset_count'] or len({x['id'] for x in a})!=len(a) or len({x['repository_path'] for x in a})!=len(a):
        raise ValueError('Index count or unique IDs/paths invalid')
    if dict(collections.Counter(x['category'] for x in a))!=data['category_counts']:
        raise ValueError('Category counts do not match')
    for x in a:
        p=PurePosixPath(x['repository_path'])
        if p.is_absolute() or '..' in p.parts or '\\' in str(p) or p.suffix!='.png' or not re.fullmatch(r'[a-f0-9]{64}',x['sha256']):
            raise ValueError('Invalid path or checksum: '+x['id'])
    return data

def tokens(s): return re.findall(r'[^\W_]+',s.casefold(),re.UNICODE)
def search(data,q='',category=None,collection=None,group=None,variant=None):
    qtokens=set(tokens(q)); out=[]
    for a in data['assets']:
        if any(v is not None and a[k]!=v for k,v in [('category',category),('collection_id',collection),('group',group),('variant',variant)]): continue
        words=set(tokens(' '.join([*a['search_terms'],a['repository_path'],a.get('educational_note','')])))
        if qtokens <= words: out.append(a)
    return out

def validate(data,root):
    root=root.resolve(); issues=[]; ok=0
    if not root.is_dir(): raise ValueError('Repository folder not found: '+str(root))
    for a in data['assets']:
        rel=a['repository_path']; p=(root/rel).resolve(); errors=[]
        if root not in p.parents: errors.append('unsafe_path')
        elif not p.is_file(): errors.append('missing')
        else:
            try:
                b=p.read_bytes()
                if len(b)<24 or b[:8]!=b'\x89PNG\r\n\x1a\n' or b[12:16]!=b'IHDR': errors.append('invalid_png_header')
                elif struct.unpack('>II',b[16:24])!=(a['width'],a['height']): errors.append('dimensions_mismatch')
                if len(b)!=a['bytes']: errors.append('size_mismatch')
                if hashlib.sha256(b).hexdigest()!=a['sha256']: errors.append('sha256_mismatch')
            except OSError as e: errors.append('read_error: '+str(e))
        if errors: issues.append({'id':a['id'],'path':rel,'errors':errors})
        else: ok+=1
    return dict(root=str(root),expected=len(data['assets']),passed=ok,failed=len(issues),issues=issues,scope='Indexed PNGs only; byte identity against local verified source; extra files not scanned')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--index',type=Path,default=HERE/'master-asset-index.json');s=p.add_subparsers(dest='command',required=True)
    q=s.add_parser('search');q.add_argument('query',nargs='?',default='');q.add_argument('--category');q.add_argument('--collection');q.add_argument('--group');q.add_argument('--variant');q.add_argument('--json',action='store_true')
    v=s.add_parser('validate');v.add_argument('--root',type=Path,default=HERE.parent);v.add_argument('--report',type=Path)
    args=p.parse_args()
    try:
        d=load(args.index)
        if args.command=='search':
            out=search(d,args.query,args.category,args.collection,args.group,args.variant)
            if args.json: print(json.dumps(out,ensure_ascii=False,indent=2))
            else:
                print(f'{len(out)} aset ditemukan')
                for a in out: print(f"{a['id']} | {a['name_id']} / {a['name_en']} | {a['variant']} | {a['repository_path']}")
            return 0
        result=validate(d,args.root); text=json.dumps(result,ensure_ascii=False,indent=2); print(text)
        if args.report: args.report.write_text(text+'\n',encoding='utf-8')
        return 1 if result['failed'] else 0
    except (OSError,ValueError,KeyError,TypeError) as e: print('ERROR:',e,file=sys.stderr);return 2
if __name__=='__main__': sys.exit(main())
