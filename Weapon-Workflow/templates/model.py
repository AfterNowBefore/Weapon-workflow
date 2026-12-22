"""This generator belongs to one project. Extend build(w) with original shapes."""
import json
from outline import profiles, stations

def build(w):
    spec=json.loads((w.folder/'parts.json').read_bytes())
    shapes={}
    if spec.get('selected'):
        candidates=json.loads((w.folder/'profiles.json').read_bytes())
        row,=[r for r in candidates if r['id']==spec['selected']]
        shapes=profiles(row)
    allowed={k:getattr(w,k) for k in ('turn','blade','plate','loft','sweep','wrap','mesh')}
    for item in spec['parts']:
        fields=dict(item)
        op=fields.pop('op')
        if 'profile' in fields:
            loops=shapes[fields.pop('profile')]
            if op=='plate':
                fields['loops']=loops
            elif op=='blade' and len(loops)==1:
                fields['stations']=stations(loops[0],fields.pop('x_depth'))
            else:
                raise ValueError('Use plate for holes or split the shape manually')
        names=fields.pop('side_regions',None)
        if names:
            fields['material']=lambda interval,j: names[j]
        allowed[op](**fields)
    for name,xyz in spec['anchors'].items():
        w.anchor(name,xyz)
    # Add custom rows, curved plates or other construction here. w.folder is
    # the project directory. The driver saves the .blend after build returns.
