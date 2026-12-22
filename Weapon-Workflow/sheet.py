"""Render any number of independent silhouettes or flat region plans, all at one scale."""
import json,html,sys,argparse,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'lib'))
from outline import profiles

def render(p,finish):
    meta=json.loads((p/'weapon.json').read_bytes())
    colors={r['name']:r['color'] for r in meta['regions']}
    rows=json.loads((p/'profiles.json').read_bytes())
    if not rows:raise ValueError("Author at least one candidate in profiles.json")
    if len({r['id'] for r in rows})!=len(rows):raise ValueError("Candidate IDs must be unique")
    drawings=[]
    for row in rows:
        shapes=profiles(row)
        if len(shapes)!=len(row['parts']):raise ValueError("Part IDs must be unique within a candidate")
        drawings.append(shapes)
    pairs=[point for drawing in drawings for rings in drawing.values() for loop in rings for point in loop]
    xs,zs=zip(*pairs)
    low,high=min(xs),max(xs)
    if not low<0<high:raise ValueError("Locate grip at X=0 between the ends")
    scale=1390/(high-low)
    cx=110-low*scale
    step=max(238,142+scale*(max(zs)-min(zs)))
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 {step*len(rows)+54:g}" width="1600" height="{step*len(rows)+54:g}">',
         '<rect width="100%" height="100%" fill="#faf8f1"/>',
         '<g font-family="sans-serif" fill="#1c4244">',
         '<text x="108" y="39" font-size="17" letter-spacing="3">WEAPON STUDY  /  MILLIMETRES  /  DASHED LINE AT GRIP</text>']
    for i,(row,shapes) in enumerate(zip(rows,drawings)):
        y=step*i+54
        cy=y+82+max(zs)*scale
        pts=[q for rings in shapes.values() for loop in rings for q in loop]
        x=[p[0] for p in pts]
        title=html.escape(row['id']+'   '+row['name'])
        out.extend([f'<path stroke="#c0c5bd" d="M108 {y}H1500"/>',
                    f'<text x="108" y="{y+40}" font-size="25">{title}</text>',
                    f'<text x="1500" text-anchor="end" y="{y+40}" font-size="20">{max(x)-min(x):.1f} mm length / {max(x):.1f} mm reach</text>',
                    f'<path stroke="#9d6b3f" stroke-dasharray="6 4" d="M{cx} {y+48}v{step-58}"/>',
                    f'<g transform="translate({cx} {cy}) scale({scale} {-scale})">'])
        for part in row['parts']:
            d=''.join('M'+'L'.join(f'{x:.5f} {z:.5f}' for x,z in ring)+'Z' for ring in shapes[part['id']])
            color=colors[part['region']] if finish else '#15242b'
            if not re.fullmatch('#[a-fA-F0-9]{6}',color): raise ValueError("Expected #RRGGBB")
            out.append(f'<path fill="{color}" fill-rule="evenodd" d="{d}"/>')
        out.append('</g>')
    return '\n'.join(out+['</g></svg>'])

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("project",type=Path)
    ap.add_argument("output",type=Path)
    ap.add_argument("--finish",action="store_true")
    args=ap.parse_args()
    svg=render(args.project,args.finish)
    with args.output.open("x",encoding="utf-8") as f:f.write(svg)
    print(args.output)
