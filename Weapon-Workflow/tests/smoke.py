"""Exercise both project types without external references or any game data."""
from pathlib import Path
import subprocess,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fixtures import fixture
root=Path(sys.argv[1]).resolve()
root.mkdir(parents=True,exist_ok=False)
tool=Path(__file__).resolve().parents[1]/'weapon.py'
def run(*args,must_fail=None):
    r=subprocess.run([sys.executable,'-I','-B',tool,*args],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    text=r.stdout.decode(errors='replace')
    if must_fail:
        if r.returncode==0 or must_fail not in text: raise RuntimeError(text)
    elif r.returncode: raise RuntimeError(text)
    else: print(text.strip(),flush=True)
for kind in ['sword','spear']:
    p=root/('test-'+kind)
    run('init',p,kind)
    run('model',p,must_fail='approval')
    meta=json.loads((p/'weapon.json').read_bytes())
    meta['approval']='Automated test fixture only'
    (p/'weapon.json').write_text(json.dumps(meta),encoding='utf-8')
    src=fixture(kind)
    if kind=='sword':
        row=dict(id='S1',name='Curve test',parts=[
            dict(id='edge',region='Steel',loops=[[[82,24],['Q',730,14,1141,132],[1141,131],['C',895,-40,325,-7,82,-21]]]),
            dict(id='grip',region='Grip',loops=[[[-220,17],[82,17],[82,-17],[-220,-17]]])])
        blade=next(s for s in src['parts'] if s['op']=='blade')
        blade['x_depth']=[[x,d] for x,_,_,d in blade.pop('stations')]
        blade['profile']='edge'
    else:
        head=next(s for s in src['parts'] if s['op']=='plate')
        row=dict(id='P1',name='Opening test',parts=[
            dict(id='head',region='Steel',loops=head.pop('loops')),
            dict(id='shaft',region='Grip',loops=[[[-1380,14],[970,14],[970,-14],[-1380,-14]]])])
        head['profile']='head'
    src['selected']=row['id']
    (p/'profiles.json').write_text(json.dumps([row],indent=2),encoding='utf-8')
    (p/'parts.json').write_text(json.dumps(src,indent=2),encoding='utf-8')
    for flag in ([],['--finish']):
        job=[sys.executable,'-I','-B',tool.parent/'sheet.py',p,p/('color.svg' if flag else 'black.svg'),*flag]
        subprocess.run(job,check=True)
    run('model',p)
    run('model',p,must_fail='protected')
    run('fit',p)
    run('build',p,'--repeat')
    rev=next((p/'revisions').iterdir())
    run('verify',rev)
    run('views',p,p/'review')
    # Corrupt a throwaway copy, never the project.
    import shutil
    bad=root/'bad'/rev.name
    shutil.copytree(rev,bad)
    (bad/'body.bwk').write_bytes(b'broken')
    run('verify',bad,must_fail='Changed file')
print('PASS both classes, fresh projects, overwrite protection and corruption rejection')
