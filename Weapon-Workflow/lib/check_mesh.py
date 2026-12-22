"""Validation and profile rasterization from the original weapon kit."""
import math,struct,zlib

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def label(s):
    return isinstance(s,str) and 0<len(s)<=64 and s.strip()==s and s.isprintable()

def parse(data,meta,layout):
    magic,n,m=struct.unpack_from("<4sII",data)
    require(magic==b"BWK1" and 3<=n<=500000 and 3<=m<=3000000 and m%3==0 and len(data)==12+28*n+4*m,"Bad mesh size")
    vertices=list(struct.iter_unpack("<6fI",data[12:12+28*n]))
    indices=struct.unpack_from("<%dI"%m,data,12+28*n)
    require(min(indices)==0 and max(indices)<n and len(set(indices))==n,"Invalid index or unused vertex")
    for x,y,z,u,v,w,r in vertices:
        require(all(math.isfinite(t) and abs(t)<100 for t in (x,y,z)) and abs(u*u+v*v+w*w-1)<.002 and r<len(meta["regions"]),"Bad vertex, normal or region")
    parts=layout["parts"]
    pos=0
    for part in parts:
        require(label(part["name"]) and part["first"]==pos and part["count"]>0 and part["count"]%3==0,"Bad part layout")
        pos+=part["count"]
    require(pos==m,"Missing parts")
    anchors={a["name"]:(a["x"],a["y"],a["z"]) for a in layout["anchors"]}
    require(len(anchors)==len(layout["anchors"]) and {"Grip","Tip","Heel"}<=anchors.keys() and
            all(label(k) and all(math.isfinite(f) and abs(f)<100 for f in v) for k,v in anchors.items()),"Invalid anchors")
    require(math.dist(anchors["Grip"],(0,0,0))<1e-5,"Grip must remain at the origin")
    lo,hi=min(v[1] for v in vertices),max(v[1] for v in vertices)
    require(lo<0<hi and abs(anchors["Tip"][1]-hi)<.002 and abs(anchors["Heel"][1]-lo)<.002,"Align Tip and Heel with solid axial ends (2 mm tolerance)")
    # Set minimums per project. Axial reach and full length are independent.
    limits=meta.get("limits_mm",{})
    require(hi*1000+.0001>=limits.get("reach_min",0) and (hi-lo)*1000+.0001>=limits.get("length_min",0),
            "Below project length or grip-to-tip minimum")
    # Intersect the actual triangles with the hand plane. An empty gap or a
    # handle shifted completely to one side cannot pass on bounds alone.
    section=[]
    for i in range(0,m,3):
        a,b,c=(vertices[t] for t in indices[i:i+3])
        require(a[-1]==b[-1]==c[-1],"Region crosses a triangle")
        ux,uy,uz=(b[k]-a[k] for k in range(3))
        vx,vy,vz=(c[k]-a[k] for k in range(3))
        require((uy*vz-uz*vy)**2+(uz*vx-ux*vz)**2+(ux*vy-uy*vx)**2>1e-28,"Collapsed triangle")
        if min(a[1],b[1],c[1])<=0<=max(a[1],b[1],c[1]):
            for p,q in ((a,b),(b,c),(c,a)):
                if (p[1]>0)!=(q[1]>0):
                    t=p[1]/(p[1]-q[1])
                    section.append(tuple(p[j]+t*(q[j]-p[j]) for j in (0,2)))
    require(section and all(min(ax)<0<max(ax) for ax in zip(*section)),"Center the handle on the grip")
    measures=dict(vertices=n,triangles=m//3,length=hi-lo,reach=hi,heel=lo,
                  grip_mm=[round(1000*(max(ax)-min(ax)),3) for ax in zip(*section)])
    return measures,vertices,indices

def profile(v,idx):
    # Same geometry and scale in broadside and top views. Scan vertical spans.
    width,height=2048,704
    lo,hi=min(p[1] for p in v),max(p[1] for p in v)
    span=max(abs(p[k]) for p in v for k in (0,2))
    scale=min((width-72)/(hi-lo),(height/4-16)/span)
    cx=width/2-scale*(lo+hi)/2
    rows=[bytearray([251])*width for _ in range(height)]
    for row in rows:
        row[round(cx)]=164
    for axis,cy in ((0,height//4),(2,3*height//4)):
        points=[(cx+p[1]*scale,cy+p[axis]*scale) for p in v]
        for i in range(0,len(idx),3):
            a,b,c=sorted(points[k] for k in idx[i:i+3])
            for x in range(math.ceil(a[0]),math.ceil(c[0])):
                p,q=(a,b) if x<b[0] else (b,c)
                y=p[1]+(q[1]-p[1])*(x-p[0])/(q[0]-p[0])
                z=a[1]+(c[1]-a[1])*(x-a[0])/(c[0]-a[0])
                for j in range(round(min(y,z)),round(max(y,z))+1):
                    rows[j][x]=23
    def chunk(k,b):
        return struct.pack(">I",len(b))+k+b+struct.pack(">I",zlib.crc32(k+b))
    return (b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",width,height,8,0,0,0,0))+
            chunk(b"IDAT",zlib.compress(b"".join(b"\0"+r for r in rows)))+chunk(b"IEND",b""))
