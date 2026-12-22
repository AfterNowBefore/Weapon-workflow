# Commands and data

Run from the extracted tool directory. Use an absolute path to the scripts if running elsewhere. Project paths may contain spaces. Use a short lowercase ID with hyphens for the final directory. Use Python 3.12 or substitute `python3` for `python`. Blender needs to be an executable on PATH, in the tested standard install location or supplied via the BLENDER environment variable. You can instead place `--blender "/full/path/to/blender"` immediately **before** the command name on each weapon.py call.

## First use

```sh
python -I -B weapon.py --help
python -I -B weapon.py init ../work/sun-sword sword --name "Sun Sword"
python -I -B weapon.py init ../work/reed-spear spear --name "Reed Spear"
```

These are two separate examples. Create only the projects requested. Use `other` for another rigid grip-mounted form within the same coordinate contract. The agent now edits the files in the chosen project. Templates start empty on purpose. Init does not invent a design or mark one approved.

For an installation test independent of a design, run `python -I -B tests/smoke.py ../check-run-01` with a new folder. This creates two disposable test projects and checks rejection of invalid operations. It takes multiple background Blender launches. No external data is needed.

## 1. Draw and measure

Fill DESIGN.md and weapon.json. Keep the project ID consistent with its folder. Set unique material `name`, `color` (#RRGGBB), `shine` (0–1), `dye` (boolean) and `effect` (none, glint or pulse). Specify global `lit`, `period` (0.1–120 seconds), and `light` tint. These describe intended behavior. The static preview uses color and approximate shine. Up to 16 regions match the original shader contract. Set `limits_mm` to the target. For the original sword scale use `{"length_min":1307.55,"reach_min":1097}`. The helper checks both independently.

profiles.json is an array of complete candidate drawings. Each candidate has a unique ID and an ordered list of named parts at the grip origin. A loop starts with [X,Z]. A subsequent pair is a straight line. Use ["Q",cx,cz,x,z] for a quadratic, ["C",c1x,c1z,c2x,c2z,x,z] for a cubic. Close implicitly. Outer loop first, then holes. All values are millimetres. Use clean non-intersecting boundaries. The polygon sampler uses 16 steps per curve by default. Subdivide complex curves or call the sampler directly with a chosen resolution in model.py. Sampled dimensions are approximate until fit.

This minimal data fragment shows the schema for one candidate. Replace it with the commissioned drawing. Make the rings and transitions specific to the chosen design.

```json
[
  {"id":"S1","name":"Upturned profile","parts":[
    {"id":"steel","region":"Steel","loops":[[[60,19],["Q",704,12,1151,98],[1151,96],["Q",760,-12,60,-18]]]},
    {"id":"handle","region":"Grip","loops":[[[-200,17],[75,17],[75,-17],[-200,-17]]]}
  ]}
]
```

```sh
python -I -B sheet.py ../work/sun-sword ../work/sun-sword/choices-01.svg
python -I -B sheet.py ../work/sun-sword ../work/sun-sword/regions-01.svg --finish
```

Open the SVGs in a browser. The board uses one grip line and scale for all candidates. Save a new output name each revision. Keep a copy of each selected input. Add layers to a separate SVG for detailed artwork. When drawing independently in another tool, keep its originals and transfer the chosen boundary landmarks to the geometry recipe. The board is optional for an existing measured drawing.

## 2. Author the geometry

Set `approval` in weapon.json to the real scope of the user's approval or direct prototype instruction. The agent makes the design decisions, writes parts.json, then extends the project's model.py where needed. Never execute an unreviewed generator. The generator is arbitrary local Blender Python even when embedded Blender auto-execution is disabled.

Minimal parts.json corresponding to the schema above follows. A finished hilt, guard, secondary layers and detailed blade require their own rows or custom code.

```json
{
  "selected":"S1",
  "anchors":{"Grip":[0,0,0],"Heel":[-200,0,0],"Tip":[1150,0,98]},
  "parts":[
    {"op":"turn","name":"Handle","material":"Grip","stations":[[-200,17],[75,17]]},
    {"op":"blade","name":"Steel","profile":"steel","material":"Steel",
     "x_depth":[[61,7],[255,6],[540,5],[800,4],[1020,3],[1150,0.3]],
     "section":[[0,-0.5],[0,0.5],[0.13,1],[0.66,0.8],[1,0.04],[1,-0.04],[0.66,-0.8],[0.13,-1]],
     "side_regions":["Steel","Steel","Steel","Edge","Edge","Edge","Steel","Steel"]}
  ]
}
```

A profile-driven blade samples top and bottom at each X in x_depth. Use strictly increasing stations just inside the drawing ends. The half-open interval rule omits the very last X. A forked or pierced shape has multiple spans, so split it into lobes, use a plate or write custom rows. The origin belongs inside the handle. Axial endpoints of Heel and Tip must be within 2 mm of the evaluated extremes. Add named effect anchors independently.

### Construction API

In `build(w)`, `w.folder` is the project directory, `w.meta` is the configuration, and `w.body` and `w.anchors` are Blender collections. The template dispatches each part to `w.<op>(**fields)`. All methods take millimetres. See [solids.py](lib/solids.py) for the implementation.

| Operation | Fields after name | Use |
| --- | --- | --- |
| turn | stations, material, sides=16, smooth=True, axis=0, offset=[0,0,0] | Each station is [axial distance, radius, optional second radius]. Axes 0,1,2 mean X,Y,Z |
| blade | stations, section, material, cap=None | Explicit rows [x,topZ,bottomZ,halfY] or the profile + x_depth form. Section pairs run once around the perimeter |
| plate | loops, y0, y1, material, wall=None, bevel=0 | Closed [X,Z] boundaries. Supply a profile ID instead of loops to reuse the drawing |
| loft | rings, material, smooth=False, cap=None, closed=False | Each ring contains the same number of [X,Y,Z] points in consistent order. Set closed only for a cyclic path |
| sweep | path, material, sides=8, smooth=True | [x,y,z,radius,optional second radius] per knot. Use extra knots at bends |
| wrap | start, end, radius, turns, material, cross=1, relief=1.1 | Crossed bands on a round grip. Adjust the core, offsets and strand relief |
| mesh | verts, faces, material, smooth=False, bevel=0 | Custom indexed geometry. Use one region or one name per face |
| anchor | name, xyz | Call in Python or set the anchors object in parts.json |

For loft, blade and turn, a Python callback `material(interval, side)` can choose a region per quad. In JSON, side_regions supplies one region per side. Touching pieces need explicit layer order. Use consistent small bevels, validate thin walls, and avoid exact co-planarity. The templates are open code. Implement bends, carved forms, rolling feathers, interwoven twists and more sophisticated transitions directly in the project as needed.

```sh
python -I -B weapon.py model ../work/sun-sword
```

This creates a metric starter in a temporary folder, loads the project's build(w), and saves a new author.blend. For direct Blender authoring use `starter` in place of `model` and edit the resulting file. Geometry goes in BODY, named empty objects in ANCHORS and reference helpers in GUIDES. Convert visible curves into meshes. Both commands refuse to overwrite author.blend. Keep guides out of BODY.

**Revisions.** Save the previous editable file and recipe together before a regeneration. Work in a fresh parent folder with the same project ID as its final component. Copy only the recipe inputs when regenerating. For a hand-edited project also copy the authoritative .blend, revise it in Blender, save, then run fit without running model. Record any extra scripts, linked dependencies or manual operations in HANDOFF.md and deliver them with the working folder.

## 3. Fit, review, publish locally

```sh
python -I -B weapon.py fit ../work/sun-sword
python -I -B weapon.py views ../work/sun-sword ../work/sun-sword/review-01
```

Inspect the printed fit folder. The top image is the broadside silhouette and the lower image shows depth. The vertical line marks the grip. views creates side, top, angle and authoring-wire PNGs from the saved mesh with a simple software renderer. The wire view shows original polygon edges before modifiers. For detail views add views.json before fitting, for example `[{"center_mm":[120,0,0],"width_mm":350,"angles_deg":[18,0,15]}]`. Use a second entry with [180,0,0] and enough width for a reverse view. Review normal game-camera distances in the engine. Record defects and re-fit after every change.

```sh
python -I -B weapon.py build ../work/sun-sword --repeat
python -I -B weapon.py verify ../work/sun-sword/revisions/REPLACE_WITH_PRINTED_DIGEST
```

Build requires the exact fit snapshot and always exports twice, even if --repeat is omitted. It saves a content-addressed revision. Inspect report.json for actual grip, reach, length, anchors, triangle budget and fingerprints. The core archive contains the .blend, config, exporter, BWK1 mesh, GLB, layout and profile. It includes the standard recipe files when present. Preserve the entire working folder and the same tool release for regeneration. Custom dependencies outside the standard recipe are the agent's responsibility. A portable revision is independent of a game's internal package manager.

## Troubleshooting

- **No Blender.** Set BLENDER to the executable. Only the Blender process imports bpy. An ordinary Python installation runs the commands.
- **No approved input or empty project.** Confirm the actual review state and complete the per-project recipe. Do not fabricate approval.
- **No span or several at X.** Check endpoint inclusion, vertical tangencies, cutouts and self-intersections. Sample inside the ends or split branches.
- **Manifold or winding failure.** Inspect the named solid alone. Fix doubled seam points, uncapped loops, zero radii or inconsistent face order. Recheck after bevel evaluation.
- **Stale fit.** If the recipe changed, confirm author.blend contains the intended edits. Re-run fit and inspect it. Do not edit the report to bypass validation.
- **Repeat mismatch.** Check ordering, random seeds, unapplied simulation, modifiers, version, dependencies and frame. Freeze a reproducible body before building.
- **Looks right from only one angle.** Compare cross-sections, rear-facing detail depth and support surfaces. Separate coplanar layers. Preserve previous views for a matched comparison.
