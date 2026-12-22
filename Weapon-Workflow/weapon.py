"""Portable workflow for independently designed, rigid game weapons."""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile, collections
from pathlib import Path
HERE=Path(__file__).resolve().parent
LIB=HERE/'lib'
sys.path.insert(0,str(LIB))
from check_mesh import parse, profile, require, label
from glb import make_glb

def read(p):
    return json.loads(p.read_bytes())
def data(obj):
    return (json.dumps(obj,indent=2,ensure_ascii=False,allow_nan=False,sort_keys=True)+'\n').encode()
def digest(b):
    return hashlib.sha256(b).hexdigest()
def sha(p):
    return digest(p.read_bytes())

def init(p,args):
    require(not p.exists(),"Choose an unused project folder")
    require(re.fullmatch(r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*',p.name) and len(p.name)<=48,"Use a short lowercase project ID with hyphens")
    palette=[('Steel','#A4C4D1',.75),('Edge','#EAF6FD',.85),('Grip','#254751',.15),('Trim','#C68532',.65)]
    regions=[dict(name=n,color=c,shine=s,effect='none',dye=True) for n,c,s in palette]
    meta=dict(version=1,id=p.name,name=args.name or p.name,kind=args.kind,regions=regions,
              light='#FFF4C9',period=3,lit=False,approval='',
              limits_mm=dict(length_min=0,reach_min=0))
    p.mkdir(parents=True)
    (p/'weapon.json').write_bytes(data(meta))
    for f in (HERE/'templates').iterdir():
        if f.is_file(): shutil.copyfile(f,p/f.name)
    print('Project prepared',p)

def config(p):
    meta=read(p/'weapon.json')
    require(meta['version']==1 and meta['id']==p.name and label(meta['name']),'Check identity and name')
    require(meta['kind'] in ('sword','spear','other'),'Unknown class')
    r=meta['regions']
    require(1<=len(r)<=16 and len({e['name'] for e in r})==len(r),'Use 1–16 unique regions')
    for e in r:
        require(label(e['name']) and re.fullmatch(r'#[0-9a-fA-F]{6}',e['color']) and type(e['dye']) is bool
            and 0<=e['shine']<=1 and e['effect'] in ('none','glint','pulse'),'Bad material region')
    require(type(meta['lit']) is bool and re.fullmatch(r'#[0-9a-fA-F]{6}',meta['light']) and .1<=meta['period']<=120,'Invalid light settings')
    require(isinstance(meta['approval'],str) and meta['approval'].strip(),'Record actual design approval or explicit prototype request in weapon.json first')
    return meta

def blender(args,*tail):
    explicit=args.blender or os.environ.get("BLENDER")
    choices=[explicit] if explicit else ["blender","/Applications/Blender.app/Contents/MacOS/Blender",
        str(Path(os.getenv('ProgramFiles',r'C:\Program Files'))/'Blender Foundation'/'Blender 5.1'/'blender.exe')]
    exe=next((shutil.which(s) for s in choices if shutil.which(s)),None)
    require(exe,"Set BLENDER to the executable or use --blender PATH before the command")
    cmd=[exe,'--background','--factory-startup','--disable-autoexec','--python-exit-code','1',*map(str,tail)]
    proc=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if proc.returncode: raise ValueError(proc.stdout.decode(errors='replace')[-3600:])

def sources(p):
    return {n:sha(p/n) for n in ['author.blend','weapon.json']} | {'io_bwk.py':sha(LIB/'io_bwk.py')}

def recipe(p):
    paths=['model.py','profiles.json','parts.json','views.json','DESIGN.md']
    return {k:sha(p/k) for k in paths if (p/k).is_file()}

def export(args,p,tmp,meta):
    before=sources(p)
    blender(args,p/'author.blend','--python',LIB/'io_bwk.py','--','export',p,tmp)
    require(before==sources(p),"Saved source changed during export")
    raw=(tmp/'body.bwk').read_bytes()
    layout=read(tmp/'layout.json')
    metrics,v,i=parse(raw,meta,layout)
    budget=collections.Counter()
    for part in layout['parts']:
        budget[re.sub(r'\.\d+$','',part['name'])]+=part['count']//3
    report=dict(recipe=recipe(p),metrics=metrics,parts=len(layout['parts']),anchors=layout['anchors'],
                body_sha256=digest(raw),layout_sha256=digest(data(layout)),sources=before,
                triangles_by_family=dict(budget),regions=[r['name'] for r in meta['regions']])
    return report,profile(v,i),v,i

def fit(args,p,meta):
    with tempfile.TemporaryDirectory() as d:
        report,img,_,_=export(args,p,Path(d),meta)
    dest=p/'fits'/digest(data(report))
    if not dest.exists():
        dest.mkdir(parents=True)
        (dest/'profile.png').write_bytes(img)
        (dest/'fit.json').write_bytes(data(report))
    require((dest/'fit.json').read_bytes()==data(report) and (dest/'profile.png').read_bytes()==img,'Fit has changed')
    print(report['metrics'],dest/'profile.png')

def build(args,p,meta):
    root=p/'revisions'
    root.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root) as td,tempfile.TemporaryDirectory() as td2:
        tmp=Path(td)/'package'
        tmp.mkdir()
        report,img,v,idx=export(args,p,tmp,meta)
        fitdir=p/'fits'/digest(data(report))
        require((fitdir/'fit.json').exists() and (fitdir/'fit.json').read_bytes()==data(report)
            and (fitdir/'profile.png').read_bytes()==img,'Run fit and inspect this saved revision first')
        again,_,_,_=export(args,p,Path(td2),meta)
        require(report==again and (tmp/'body.bwk').read_bytes()==(Path(td2)/'body.bwk').read_bytes(),
                'Repeat export disagreement')
        require(sources(p)==report['sources'],'Source changed during repeat')
        for n in ['author.blend','weapon.json',*report['recipe']]: shutil.copyfile(p/n,tmp/n)
        require(all(sha(tmp/k)==h for k,h in report['recipe'].items()),'Recipe changed during build')
        shutil.copyfile(LIB/'io_bwk.py',tmp/'io_bwk.py')
        (tmp/'profile.png').write_bytes(img)
        (tmp/'weapon.glb').write_bytes(make_glb(v,idx,meta['regions']))
        report['repeat_sha256']=again['body_sha256']
        report['files']={f.name:sha(f) for f in tmp.iterdir()}
        (tmp/'report.json').write_bytes(data(report))
        rev=sha(tmp/'report.json')
        dest=root/rev
        if not dest.exists(): tmp.rename(dest)
        verify(dest)
        print('New revision',dest)

def verify(folder):
    report=read(folder/'report.json')
    require(sha(folder/'report.json')==folder.name,'Revision name or report changed')
    for name,h in report['files'].items():
        require(Path(name).name==name and sha(folder/name)==h,'Changed file '+name)
    require(sources_archive(folder)==report['sources'],'Archived inputs changed')
    raw=(folder/'body.bwk').read_bytes()
    layout=read(folder/'layout.json')
    meta=read(folder/'weapon.json')
    measures,v,idx=parse(raw,meta,layout)
    require(measures==report['metrics'] and digest(data(layout))==report['layout_sha256'],'Layout or measurements changed')
    require(digest(raw)==report['body_sha256']==report['repeat_sha256'],'Body changed')
    require((folder/'weapon.glb').read_bytes()==make_glb(v,idx,meta['regions']),'Interchange geometry changed')
    print('Verified',meta['id'],measures['triangles'],'triangles',digest(raw))

def sources_archive(folder):
    return {key:sha(folder/key) for key in ('author.blend','weapon.json','io_bwk.py')}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--blender')
    sub=parser.add_subparsers(required=True,dest='cmd')
    initcmd=sub.add_parser('init')
    initcmd.add_argument('project',type=Path)
    initcmd.add_argument('kind',choices=['sword','spear','other'])
    initcmd.add_argument('--name')
    for cmd in ['starter','model','fit','build','verify','views']:
        s=sub.add_parser(cmd)
        s.add_argument('project',type=Path,help='revision directory for verify, project directory otherwise')
        if cmd=='build': s.add_argument('--repeat',action='store_true',help='Always enabled')
        if cmd=='views': s.add_argument('new_folder',type=Path)
    args=parser.parse_args()
    p=args.project.resolve()
    if args.cmd=='init': return init(p,args)
    if args.cmd=='verify': return verify(p)
    meta=config(p)
    if args.cmd=='fit': return fit(args,p,meta)
    if args.cmd=='build': return build(args,p,meta)
    if args.cmd=='views':
        dest=args.new_folder.resolve()
        require(not dest.exists(),"Choose a new review folder")
        blender(args,p/'author.blend','--python',LIB/'views.py','--',dest)
        print('Check',dest)
        return
    target=p/'author.blend'
    require(not target.exists(),"Existing author.blend protected. Work in a fresh revision folder.")
    with tempfile.TemporaryDirectory(dir=p) as td:
        path=Path(td)
        base=path/'starter.blend'
        blender(args,'--python',LIB/'io_bwk.py','--','init',p,base)
        if args.cmd=='model':
            candidate=path/'model.blend'
            blender(args,base,'--python',LIB/'author.py','--',p,candidate)
        else: candidate=base
        with target.open('xb') as f: f.write(candidate.read_bytes())
    print('Saved',target)

if __name__=='__main__':
    try: main()
    except (ValueError,KeyError,OSError,TypeError,IndexError) as error: sys.exit('Weapon workflow: '+str(error))
