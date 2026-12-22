"""Starter and BWK1 export. Call via reproduce.py."""
import json, math, struct, sys
from pathlib import Path
import bpy, bmesh
from mathutils import Vector

task, root, out = sys.argv[sys.argv.index("--")+1:]
root, out = Path(root), Path(out)
brief = json.loads((root/"weapon.json").read_text(encoding="utf-8-sig"))
sword = brief["kind"] == "sword"

def require(value, message):
    if not value:
        raise ValueError(message)

def starter():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = brief["id"]
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.length_unit = "MILLIMETERS"
    for name in ("BODY", "ANCHORS", "GUIDES"):
        scene.collection.children.link(bpy.data.collections.new(name))
    for region in brief["regions"]:
        mat = bpy.data.materials.new(region["name"])
        mat.use_fake_user = True
        mat.diffuse_color = [pow(int(region["color"][i:i+2],16)/255,2.2) for i in (1,3,5)] + [1]
    ends = (-.22,1.11) if sword else (-1.465,1.465)
    for label, x in (("Grip",0), ("Tip",ends[1]), ("Heel",ends[0])):
        ob = bpy.data.objects.new(label,None)
        ob.location.x = x
        ob.empty_display_size = .035
        ob.show_name = True
        bpy.data.collections["ANCHORS"].objects.link(ob)
    guide = bpy.data.objects.new("Hand clearance reference",None)
    guide.empty_display_type = "CUBE"
    guide.empty_display_size = 1
    guide.scale = (.055,.019,.019)
    bpy.data.collections["GUIDES"].objects.link(guide)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                view = area.spaces.active
                view.shading.color_type="MATERIAL"
                view.clip_start=.0005
                view.region_3d.view_rotation=(.70710678,.70710678,0,0)
                view.region_3d.view_location=((ends[0]+ends[1])/2,0,0)
                view.region_3d.view_distance=1.6 if sword else 3.4
                view.region_3d.view_perspective="ORTHO"
    require(not out.exists(), "Preserve existing source")
    bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True)

def unity(p):
    return (-p.z, p.x, p.y)

def export():
    scene=bpy.context.scene
    deps=bpy.context.evaluated_depsgraph_get()
    regions=[r["name"] for r in brief["regions"]]
    anchors=[]
    for ob in sorted(bpy.data.collections["ANCHORS"].all_objects,key=lambda x:x.name):
        require(ob.type=="EMPTY", "Use named empties for anchors")
        p=unity(ob.evaluated_get(deps).matrix_world.translation)
        anchors.append(dict(name=ob.name,x=p[0],y=p[1],z=p[2]))
    verts, indices, parts = {}, [], []
    for ob in sorted(bpy.data.collections["BODY"].all_objects,key=lambda x:x.name):
        if ob.hide_render or ob.type=="EMPTY":
            continue
        require(ob.type=="MESH", ob.name+": convert to mesh first")
        ev=ob.evaluated_get(deps)
        mesh=ev.to_mesh()
        try:
            world=ev.matrix_world
            normal=world.to_3x3().inverted().transposed()
            bm=bmesh.new()
            bm.from_mesh(mesh)
            require(bm.faces and all(v.link_faces for v in bm.verts) and
                    all(e.is_manifold and e.is_contiguous for e in bm.edges) and
                    bm.calc_volume(signed=True)>0, ob.name+": use closed solids with outward normals")
            bm.free()
            mesh.calc_loop_triangles()
            normals=mesh.corner_normals
            first=len(indices)
            for t in mesh.loop_triangles:
                require(t.material_index<len(ev.material_slots), ob.name+": missing material")
                mat=ev.material_slots[t.material_index].material
                require(mat and mat.name in regions, ob.name+": material must match a region")
                zone=regions.index(mat.name)
                for loop in (reversed(t.loops) if world.to_3x3().determinant()>0 else t.loops):
                    pos=unity(world@mesh.vertices[mesh.loops[loop].vertex_index].co)
                    n=unity((normal@normals[loop].vector).normalized())
                    packed=struct.pack("<6fI",*pos,*n,zone)
                    indices.append(verts.setdefault(packed,len(verts)))
            parts.append(dict(name=ob.name,first=first,count=len(indices)-first))
        finally:
            ev.to_mesh_clear()
    require(verts,"Add authored solids to BODY")
    data=struct.pack("<4sII",b"BWK1",len(verts),len(indices))+b"".join(verts)+struct.pack("<%dI"%len(indices),*indices)
    (out/"body.bwk").write_bytes(data)
    (out/"layout.json").write_text(json.dumps(dict(anchors=anchors,parts=parts),sort_keys=True,allow_nan=False),encoding="utf-8")

if task=="init":
    starter()
elif task=="export":
    export()
else:
    raise ValueError(task)
