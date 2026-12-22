"""Shared millimetre outlines for the silhouette board and Blender solids.
X is along the weapon, Z is up. Each subpath closes automatically.
"""
import math

def sample(loop,steps=16):
    # List of [x,z], ["Q",cx,cz,x,z] and ["C",c1x,c1z,c2x,c2z,x,z].
    pts=[]
    for command in loop:
        if len(command)==2:
            pts.append(tuple(map(float,command)))
            continue
        if not pts or (command[0],len(command)) not in (('Q',5),('C',7)):
            raise ValueError('Each loop begins with [x,z]. Supply a line, Q or C thereafter.')
        controls=[pts[-1]]+list(zip(command[1::2],command[2::2]))
        for j in range(1,steps+1):
            t=j/steps
            row=controls
            while len(row)>1:
                row=[tuple(a+(b-a)*t for a,b in zip(u,v)) for u,v in zip(row,row[1:])]
            pts.append(row[0])
    if pts and pts[-1]==pts[0]:pts.pop()
    if len(set(pts))<3 or not all(math.isfinite(v) for p in pts for v in p):
        raise ValueError('Invalid closed loop')
    return pts

def intervals(loop,x):
    """Return spans at x. Half-open crossing rule. Use stations just inside endpoints."""
    heights=sorted(z+(v-z)*(x-a)/(b-a) for (a,z),(b,v) in zip(loop,loop[1:]+loop[:1])
                   if (a<=x<b or b<=x<a))
    if len(heights)%2: raise ValueError("Open slice")
    return list(zip(heights[::2],heights[1::2]))

def stations(loop,x_depth):
    rows=[]
    for x,half_y in x_depth:
        spans=intervals(loop,x)
        if len(spans)!=1:
            raise ValueError(f"Need one continuous span at {x} mm. Split branches or openings first.")
        low,high=spans[0]
        rows.append([x,high,low,half_y])
    return rows

def profiles(row):
    return {p['id']:[sample(r) for r in p['loops']] for p in row['parts']}
