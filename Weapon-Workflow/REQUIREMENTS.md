# Requirements and inputs

## What the receiving agent needs

| Capability | Required for | Tested configuration |
| --- | --- | --- |
| Agent able to read files, write code and run local commands | Autonomous execution | A terminal-capable coding agent. No vendor-specific prompt syntax |
| Image viewing | Reading concept art and checking results | An image-capable agent or a person who can inspect the supplied and generated views |
| Python on the host | Command wrapper, board, mesh validation and interchange packaging | CPython 3.12.10, standard library only |
| Blender executable | Authoring, inspection, export | Blender 5.1.1 on Windows x64, factory startup, bundled bpy, bmesh, mathutils and NumPy for proof images |
| Writable project and temporary space | New sources, two independent exports, previews and revision archive | Keep source art and earlier revisions intact. Use a writable local drive |
| Vector editor, image generator or drawing code | Detailed art if a user has not supplied it | The included Python SVG board covers flat shapes and colors. Finish artwork can be authored in any suitable tool |
| Target host, equipped reference and scene access | Actual hand contact, motion, custom shader, VFX and runtime profiling | The original integration was a separate Unity lab. Blender and GLB do not require Unity |

The supplied commands use no network, API token, external model service, premium plugin, downloaded model, npm or pip packages. No specific language model is mandatory. If the agent only chats or returns image-to-mesh generations, give this folder to an agent with Blender and shell access, or execute the returned scripts locally. The agent must be able to design and code forms. A file extension or prompt alone cannot supply that work.

For consistency, use the tested versions. Other operating systems and versions have not been verified here. The original projects used a mix of SVG, JavaScript and Python for drawing, plus Blender Python for geometry. The portable board and geometry library consolidate the usable steps in Python.

## Intake the agent completes

| Gather | If absent |
| --- | --- |
| Weapon class, one or both hands, world scale, target use, visual style, excluded motifs | Infer a reasonable design from the brief. Document assumptions |
| Reference pictures, silhouette choice, approved revisions, geometry to retain, pattern or outfit | Start with a shape study. Never require a full technical specification |
| A reliable distance such as grip diameter, full rigid length or hand-to-tip length | Use the historical starting proportions below for a similar character, then review scale |
| Hand pivot, forward and up vectors, target axes, inherited scale, grip travel, left/right mirroring | Begin in local coordinates at unit scale. Mark exact mounting untested |
| Camera distance, screen resolution, scene lighting, number visible, hardware, frame and material budgets | Keep geometry adjustable. Count triangles and materials. Avoid claiming a performance budget |
| Unlit and lit appearance, palette, independent tint groups, moving parts, anchor points and motion timing | Preserve a complete rigid body. Separate optional effect work |
| Desired formats, units, engine version, render pipeline, import settings, access to poses and animations | Deliver the Blender source and static GLB. State the downstream work that remains |

## Historical scale rules and how to adapt them

The original sword standard came from measuring two equipped reference bodies. A 1,137 mm reference at 1.15 mount scale gives **1,307.55 mm** minimum rigid length before inherited character scaling. The matching minimum reach is **1,097 mm** from grip to point. Set both if reproducing that scale policy. The distance from grip to heel also matters. A long pommel cannot make up for lost tip reach.

For a spear, the original comparison was about **2,930 mm** overall, **1,465 mm** from the reference grip to the point and **36–37 mm** through the reference shaft. Some finished poles are slimmer, asymmetric or shorter. Compare head mass, openings, shaft taper and both ends by eye. An ornate twist can be twice as wide as the hand section. Measure its widest span and check both hands.

The portable defaults leave length and reach minimums at zero. Set project-specific minima in weapon.json. The validator requires a handle crossing the grip plane and solid geometry on both sides of it. For a one-sided tool, an offset grip, bow, chain, flexible weapon, firearm or articulated design, adapt the mounting tests, moving components and export contract before claiming support. The built-in tests cover rigid, grip-mounted melee weapons.
