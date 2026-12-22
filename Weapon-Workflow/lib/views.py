"""Optional orthographic proof images from the actual mesh, using Blender's NumPy."""
import bpy, sys, zlib, struct, json
import numpy as np
from pathlib import Path
from mathutils import Euler

out=Path(sys.argv[sys.argv.index('--')+1])
out.mkdir(parents=True,exist_ok=False)
deps=bpy.context.evaluated_depsgraph_get()
def png(name, image):
    def part(tag,payload):
        return struct.pack('>I',len(payload))+tag+payload+struct.pack('>I',zlib.crc32(tag+payload))
    h,w=image.shape[:2]
    def byterows():
        for line in image:
            yield b'\x00'+line.tobytes()
    (out/name).write_bytes(b'\x89PNG\r\n\x1a\n'+part(b'IHDR',struct.pack('>2I5B',w,h,8,2,0,0,0))+
                          part(b'IDAT',zlib.compress(b''.join(byterows()),8))+part(b'IEND',b''))

def shot(name, width, height, span, focus, rotation, wire=False):
    W,H=width*2,height*2
    rgb=np.full((H,W,3),[242,241,234],dtype=np.uint8)
    zbuf=np.full((H,W),-1e10,np.float32)
    trans=np.array(Euler(rotation).to_matrix(),dtype='f')
    def project(v):
        u=(v-focus)@trans.T*(W/span)
        return np.stack([W/2+u[:,0],H/2-u[:,2],-u[:,1]],axis=1)
    for ob in bpy.data.collections['BODY'].all_objects:
        if ob.type!='MESH' or ob.hide_render:continue
        m=ob.data if wire else ob.evaluated_get(deps).data
        corners=project(np.array([ob.matrix_world@v.co for v in m.vertices]))
        if np.any(corners[:,:2].max(axis=0)<0) or np.any(corners[:,:2].min(axis=0)>[W,H]): continue
        edges=set(m.edge_keys) if wire else set()
        ns=np.array([ob.matrix_world.to_3x3().inverted().transposed()@n.vector for n in m.corner_normals])@trans.T
        palette=[np.array(mat.diffuse_color[:3])**(1/2.2)*255 for mat in m.materials]
        for tri in m.loop_triangles:
            ids=list(tri.vertices)
            pts=corners[ids]
            p,q,r=pts
            x0,y0=np.maximum(0,np.ceil(pts[:,:2].min(axis=0)).astype(int))
            x1,y1=np.minimum([W,H],np.floor(pts[:,:2].max(axis=0)).astype(int)+1)
            if x0>=x1 or y0>=y1: continue
            dx,dy=q[:2]-p[:2]
            ex,ey=r[:2]-p[:2]
            det=dx*ey-dy*ex
            if det>=-1e-9: continue
            X=np.arange(x0,x1)[None,:]-p[0]
            Y=np.arange(y0,y1)[:,None]-p[1]
            b=(X*ey-Y*ex)/det
            c=(Y*dx-X*dy)/det
            a=1-b-c
            z=a*p[2]+b*q[2]+c*r[2]
            depth=zbuf[y0:y1,x0:x1]
            yes=(a>=-1e-6)&(b>=-1e-6)&(c>=-1e-6)&(z>depth)
            if not yes.any(): continue
            depth[yes]=z[yes]
            w=np.stack((a[yes],b[yes],c[yes]),axis=1)
            n=w@ns[list(tri.loops)]
            n/=np.linalg.norm(n,axis=1,keepdims=True).clip(1e-8)
            lam=np.clip(n@[-.27,-.68,.68],0,1)
            shine=np.clip(n@[-.13,-.919,.37],0,1)**22
            tint=np.array([201,205,206]) if wire else palette[tri.material_index]
            values=(.61+.47*lam[:,None])*tint+shine[:,None]*(21 if wire else 47)
            if wire:
                # Only draw actual polygon edges, never diagonals from rasterization.
                fades=np.ones(len(w))
                for k in range(3):
                    j,l=(k+1)%3,(k+2)%3
                    if tuple(sorted((ids[j],ids[l]))) in edges:
                        distance=w[:,k]*abs(det)/max(1e-9,np.linalg.norm(pts[j,:2]-pts[l,:2]))
                        fades=np.minimum(fades,np.clip((distance-.35)/1.1,0,1))
                values=values*fades[:,None]+np.array([28,40,45])*(1-fades[:,None])
            rgb[y0:y1,x0:x1][yes]=np.clip(values,0,255).astype('uint8')
    png(name,rgb.reshape(height,2,width,2,3).mean(axis=(1,3)).astype('uint8'))
    print('Saved',name,flush=True)
points=np.array([ob.matrix_world@v.co for ob in bpy.data.collections['BODY'].all_objects
                 if ob.type=='MESH' and not ob.hide_render for v in ob.evaluated_get(deps).data.vertices])
def whole(name,angles,wire=False):
    rotation=np.array(Euler(angles).to_matrix())
    projected=points@rotation.T
    low,high=projected.min(axis=0),projected.max(axis=0)
    ext=high-low
    ratio=min(5,max(1,ext[0]/max(ext[2],1e-6)))
    span=1.10*max(ext[0],ext[2]*ratio)
    center=rotation.T@((high+low)*.5)
    shot(name,1800,round(1800/ratio),span,center,angles,wire)
whole('side.png',(0,0,0))
whole('top.png',(np.pi/2,0,0))
whole('angle.png',(.46,0,-.30))
whole('wire.png',(.46,0,-.30),True)
spec=Path(bpy.data.filepath).parent/'views.json'
if spec.exists():
    for i,view in enumerate(json.loads(spec.read_bytes())):
        for wire in [False,True]:
            name=f"detail-{i+1}-"+("wire" if wire else "color")+".png"
            shot(name,1280,640,view["width_mm"]*.001,np.array(view["center_mm"])*.001,
                 np.radians(view.get('angles_deg',[18,0,15])),wire)
