"""Generate a new candidate from the project's own drawing and construction program."""
from pathlib import Path
import bpy,json,sys,runpy
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from solids import Workshop
folder,target=map(Path,sys.argv[sys.argv.index("--")+1:])
if target.exists() or target.suffix!='.blend':
    raise ValueError("Choose an unused .blend path")
meta=json.loads((folder/'weapon.json').read_text(encoding='utf-8-sig'))
w=Workshop(meta,folder)
sys.path.insert(0,str(folder))
recipe=runpy.run_path(str(folder/'model.py'))
recipe['build'](w)
if not w.body.all_objects: raise ValueError('No solids built')
for scr in bpy.data.screens:
    for area in scr.areas:
        for s in area.spaces:
            if s.type=='FILE_BROWSER' and s.params:
                s.params.directory=b'/'*256
                s.params.directory=b'//'
            if s.type=='VIEW_3D':
                s.overlay.show_extras=False
                s.overlay.show_floor=s.overlay.show_ortho_grid=s.overlay.show_cursor=False
                s.overlay.show_axis_x=s.overlay.show_axis_y=False
                hi=w.anchors.objects["Tip"].location.x
                lo=w.anchors.objects["Heel"].location.x
                s.region_3d.view_location=((hi+lo)/2,0,0)
                s.region_3d.view_distance=max(.1,.81*(hi-lo))
bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True)
