"""Closed-solid construction in grip-relative mm. Run inside Blender via weapon.py model."""
import bpy, bmesh, math
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
from math import sin, cos, tau

class Workshop:
    def __init__(self, meta, folder):
        self.meta, self.folder = meta, folder
        self.body=bpy.data.collections["BODY"]
        self.anchors=bpy.data.collections["ANCHORS"]
        self.materials={r["name"]:bpy.data.materials[r["name"]] for r in meta["regions"]}
        if self.body.all_objects:
            raise ValueError("Model only on a fresh starter")

    def anchor(self, name, xyz):
        ob=self.anchors.objects.get(name)
        if ob is None:
            ob=bpy.data.objects.new(name,None)
            self.anchors.objects.link(ob)
            ob.empty_display_size=.014
        ob.location=Vector(xyz)*.001
        return ob

    def mesh(self,name,verts,faces,material,smooth=False,bevel=0):
        """Materials are a region name or one region name per face. Depth is Blender Y."""
        mesh=bpy.data.meshes.new(name)
        mesh.from_pydata([Vector(v)*.001 for v in verts],[],faces)
        if mesh.validate() or not mesh.polygons: raise ValueError(name+" invalid mesh")
        mats=[material]*len(faces) if isinstance(material,str) else list(material)
        if len(mats)!=len(faces): raise ValueError(name+" region count")
        names=list(dict.fromkeys(mats))
        for key in names: mesh.materials.append(self.materials[key])
        for f,m in zip(mesh.polygons,mats):
            f.material_index=names.index(m)
            f.use_smooth=smooth
        bm=bmesh.new()
        try:
            bm.from_mesh(mesh)
            bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
            if bm.calc_volume(signed=True)<0:
                bmesh.ops.reverse_faces(bm,faces=list(bm.faces))
            if any(not e.is_manifold or not e.is_contiguous for e in bm.edges) or bm.calc_volume(signed=True)<=0:
                raise ValueError(name+" open, inconsistent or flat solid")
            bm.to_mesh(mesh)
        finally:
            bm.free()
        mesh.update()
        ob=bpy.data.objects.new(name,mesh)
        self.body.objects.link(ob)
        if bevel:
            mod=ob.modifiers.new("Edge polish","BEVEL")
            mod.width=bevel*.001
            mod.segments=2
            mod.limit_method='ANGLE'
            mod.angle_limit=.52
            mod.harden_normals=True
        return ob

    def loft(self,name,rings,material,smooth=False,cap=None,closed=False):
        """Rings have equal counts. material may be a function of interval and side."""
        rings=[list(r) for r in rings]
        n,k=len(rings[0]),len(rings)
        if n<3 or k<(3 if closed else 2) or any(len(r)!=n for r in rings): raise ValueError(name+" invalid rings")
        faces=[]; labels=[]
        for i in range(k if closed else k-1):
            a,b=i*n,((i+1)%k)*n
            for j in range(n):
                u=(j+1)%n
                faces.append((a+j,a+u,b+u,b+j))
                labels.append(material(i,j) if callable(material) else material)
        if not closed:
            faces.extend([tuple(range(n)),tuple(range(n*(k-1),n*k))])
            labels.extend([cap or labels[0],cap or labels[-1]])
        return self.mesh(name,[p for row in rings for p in row],faces,labels,smooth)

    def turn(self,name,stations,material,sides=16,smooth=True,axis=0,offset=(0,0,0)):
        """Axial stations (distance,radius[,second_radius]); axis 0=X, 1=Y, 2=Z."""
        rings=[]
        for t,a,*other in stations:
            b=other[0] if other else a
            if min(a,b)<=0: raise ValueError(name+" end with a tiny ring, not a zero radius")
            row=[]
            for j in range(sides):
                u=tau*j/sides
                p=[a*cos(u),b*sin(u)]
                p.insert(axis,t)
                row.append(Vector(p)+Vector(offset))
            rings.append(row)
        return self.loft(name,rings,material,smooth)

    def blade(self,name,stations,section,material,cap=None):
        """Rows (x,top Z,bottom Z,half Y). Section pairs (down fraction,signed depth factor)."""
        rings=[]
        for x,top,low,d in stations:
            if top<=low or d<=0: raise ValueError(name+" collapsed station")
            rings.append([(x,q*d,top+(low-top)*f) for f,q in section])
        return self.loft(name,rings,material,cap=cap)

    def plate(self,name,loops,y0,y1,material,wall=None,bevel=0):
        """Outer ring then holes in (X,Z). Simple loops only. Explicit side walls."""
        pts=[]; faces=[]; labels=[]; polygons=[]
        for i,ring in enumerate(loops):
            r=list(ring)
            if r[0]==r[-1]: r.pop()
            area=sum(x*v-z*u for (x,z),(u,v) in zip(r,r[1:]+r[:1]))
            if (area>0)!=(i==0): r.reverse()
            polygons.append([Vector((x,z,0)) for x,z in r])
            pts.extend(r)
        n=len(pts); off=0
        for ring in polygons:
            for j in range(len(ring)):
                a,b=off+j,off+(j+1)%len(ring)
                faces.append((a,b,b+n,a+n));labels.append(wall or material)
            off+=len(ring)
        for tri in tessellate_polygon(polygons):
            faces.extend([tuple(tri),tuple(t+n for t in tri)])
            labels.extend([material,material])
        return self.mesh(name,[(x,y,z) for y in (y0,y1) for x,z in pts],faces,labels,bevel=bevel)

    def sweep(self,name,path,material,sides=8,smooth=True):
        """Continuous frames along (x,y,z,radius[,second_radius]) knots."""
        path=list(path)
        pts=[Vector(p[:3]) for p in path]
        rings=[]; u=None
        for j,p in enumerate(pts):
            tangent=(pts[min(len(pts)-1,j+1)]-pts[max(0,j-1)]).normalized()
            if tangent.length<.9: raise ValueError(name+" invalid tangent")
            if u is None or abs(u.dot(tangent))>.999: u=tangent.orthogonal()
            u=(u-tangent*u.dot(tangent)).normalized()
            v=tangent.cross(u)
            a=path[j][3]; b=path[j][4] if len(path[j])>4 else a
            if min(a,b)<=0: raise ValueError(name+" empty sweep section")
            rings.append([p+a*cos(tau*k/sides)*u+b*sin(tau*k/sides)*v for k in range(sides)])
        return self.loft(name,rings,material,smooth)

    def wrap(self,name,start,end,radius,turns,material,cross=1,relief=1.1):
        """Closed interleaved bands on a round core. Set the core just below radius."""
        step=(end-start)/turns
        for i in range(turns):
            for sign in (-1,1):
                rows=[]
                for j in range(16):
                    u=tau*j/16
                    mid=start+(i+.5)*step+sign*step*.46*cos(2*u)
                    r=radius+sign*cross*.18*relief*sin(2*u)
                    rows.append([(mid+h*step, (r+k*relief)*cos(u),(r+k*relief)*sin(u))
                                 for h,k in [(-.18,-1.4),(-.18,-.4),(-.1,0),(.1,0),(.18,-.4),(.18,-1.4)]])
                self.loft(name,rows,material,True,closed=True)
