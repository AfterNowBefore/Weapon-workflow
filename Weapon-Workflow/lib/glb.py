"""Optional portable preview. Repack the validated triangles without changing their shape."""
import json, struct

def make_glb(vertices, indices, regions):
    # BWK1 -> glTF. The reflection requires reversing each triangle.
    def basis(v):
        return v[1], -v[0], -v[2]
    doc=dict(asset=dict(version="2.0",generator="Weapon workflow"), scene=0,
             scenes=[dict(nodes=[0])],nodes=[dict(name="Weapon body",mesh=0)],
             meshes=[dict(primitives=[])], materials=[], accessors=[],bufferViews=[])
    blob=bytearray()
    def accessor(rows,fmt,kind,component,target,**extra):
        while len(blob)%4: blob.append(0)
        start=len(blob)
        pack=struct.Struct('<'+fmt).pack
        for row in rows:
            blob.extend(pack(*row))
        k=len(doc['bufferViews'])
        doc['bufferViews'].append(dict(buffer=0,byteOffset=start,byteLength=len(blob)-start,target=target))
        doc['accessors'].append(dict(bufferView=k,componentType=component,count=len(rows),type=kind,**extra))
        return k
    pts=[basis(v) for v in vertices]
    pos=accessor(pts,"3f","VEC3",5126,34962,min=list(map(min,zip(*pts))),max=list(map(max,zip(*pts))))
    norm=accessor([basis(v[3:6]) for v in vertices],"3f","VEC3",5126,34962)
    faces=[[] for _ in regions]
    for n in range(0,len(indices),3):
        a,b,c=indices[n:n+3]
        faces[vertices[a][-1]].extend([(c,),(b,),(a,)])
    for zone,r in enumerate(regions):
        rgb=[(int(r["color"][i:i+2],16)/255)**2.2 for i in (1,3,5)]
        pbr=dict(baseColorFactor=rgb+[1],metallicFactor=.25*r["shine"],roughnessFactor=.78-.46*r["shine"])
        doc["materials"].append(dict(name=r["name"],pbrMetallicRoughness=pbr))
        if not faces[zone]: continue
        ix=accessor(faces[zone],"I","SCALAR",5125,34963)
        doc["meshes"][0]["primitives"].append(dict(attributes=dict(POSITION=pos,NORMAL=norm),indices=ix,material=zone))
    doc["buffers"]=[dict(byteLength=len(blob))]
    desc=json.dumps(doc,separators=(',',':'),allow_nan=False).encode()
    desc+=b' '*(-len(desc)%4)
    return (struct.pack("<4sII",b"glTF",2,28+len(desc)+len(blob))+
            struct.pack("<I4s",len(desc),b"JSON")+desc+
            struct.pack("<I4s",len(blob),b"BIN\x00")+blob)
