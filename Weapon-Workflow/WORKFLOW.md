# From a reference to an editable game weapon

This is a design and modeling process. The agent authors a different construction program for each design. In the original work, the same measured outline often drove the concept drawing and the Blender model. A color PNG was one rendering of that information. It did not encode the unseen thickness, the backs of ornaments or the topology.

## 1 · Establish the target

Read the selected art, revision notes and pose together. Resolve conflicts by using the latest user decision for intent, measured drawings for proportions, the actual saved model for geometry and the equipped game model for live behavior. Keep old revisions intact. Record hard constraints, artistic guesses and review status.

If starting from text, establish shape language first. Decide how mass, negative space, line direction and ornament will read at play distance. Give each option a different structure. A shared weapon with four sets of decorations fails this stage. For an open selection, prepare four swords and/or four spears independently. Show previous approved silhouettes at the same scale where available. Break an explicit hybrid into named components and redraw the joined silhouette before modeling.

## 2 · Create a measured drawing

Start in the weapon's local coordinates. The pivot is the origin. Length increases toward the striking tip. Establish a horizontal baseline and place the heel to the left. X measures length, Z is up on the page, Y is signed thickness. Use millimetres in the construction code and metres in Blender. Convert once.

**With a flat image**, choose two points a known distance apart. Correct rotation first. In an orthographic view with grip at (u₀,v₀), compute millimetres per pixel as known distance divided by pixel distance. Then X = (u − u₀) × scale and Z = (v₀ − v) × scale. For example, a 1,400 mm span over 2,000 pixels is 0.7 mm per pixel. A point 1,600 pixels right and 100 pixels above the grip is (1,120, 70) mm. Trace landmarks at the extreme ends, bends, shoulders, taper changes, grip limits and all through-holes. Use smooth curves between landmarks. Keep ornament in separate layers. If the picture is foreshortened, use it for style, document uncertain measurements and reconstruct a plausible straight-on drawing before deriving dimensions.

**With vectors**, preserve the actual coordinates and path IDs. Store independently named loops. Keep inner cutouts inside their outer boundary. Avoid self-crossings, duplicated vertices and zero-width tips. Save both an editable drawing and an outline to compare. The supplied profiles.json supports straight lines and quadratic and cubic curves. Review the black silhouette first, then lay in the material groups. The same sampled loop can be used by the sheet and a blade or plate in Blender.

**With existing 3D**, keep the editable source as the authority. Reproduce the issue on the current revision. Use the generator for sections only if it still reproduces the hand edits, or port those edits into a deliberate post-process. Never rebuild over an artist's saved work.

## 3 · Finish the concept

Draw a full effects-off profile, grip and joint close-up, tip and rear end. Make metal boundaries and edge bevels legible independently of texture. Specify which marks are enamel or paint, which are raised and which break the outer contour. Add an effects-on study separately if relevant. Indicate how and where the weapon is held. A posed illustration can establish visual balance but the measured profile controls lengths.

For a cutout, compare openings against the black study. Compare widths at several fixed X positions and overlay the endpoints and grip. For patterned work, clip finish art to the accepted silhouette unless a new projection is deliberately approved. In some original projects a vector mask locked the painted alpha to the black drawing. The portable color sheet is a base for further drawing. Check the final detailed design with the owner unless the user has already authorized construction.

## 4 · Design the invisible dimension

Write the plan in DESIGN.md before generating mesh. At each landmark record X, upper and lower Z, half-depth Y, ridge/edge placement, region boundaries and intended overlap. Mark which values were measured or chosen. A side view constrains two axes. The third axis is designed. Rotate a grey blockout around the length axis early. Confirm front, back, top, end and oblique reads before spending geometry on small details.

| Shape | Construction choice | Check |
| --- | --- | --- |
| Katana, saber, dagger or jian | Loft ordered cross-sections sampled along the spine. Give the spine, bevel, ridge, fuller and cutting edge separate strips where the design requires them | Ends taper in both width and depth. Keep a tiny finite cap, no collapsed triangles |
| Bent handle or organic blade | Build a curved centerline and transport a consistent local frame along it. Loft elliptical or custom cross-sections | No flipped or twisted sections. The intended grip still crosses the origin |
| Guard, open head, pommel, ring or cutout | Extrude outer and inner contours to distinct depth planes. Orient holes oppositely, connect walls, tessellate caps, bevel selected edges | Check actual openings from front, rear and glancing angles. Flat black paint cannot replace a through-hole |
| Shaft, ferrule, socket, collar, jewel, bell | Turn a radius profile around the correct axis. Vary radius and side count at shoulders | Check cylindrical highlights, hand clearance and smooth shading |
| Flower petals, feather, wing, fin | Sweep a centerline with independently varying width, depth, camber and offset. Use closed ribs with a raised center or bent edges | Separate layers in Y. Check the edge-on stack and the gaps between tips |
| Braid, cord, piping, inlay or twist | Sweep a small section along the path. Move crossing strands above and below one another, or project relief onto the base using surface samples | Avoid floating trim, paper-thin silhouettes, embedded details and coincident outer faces |
| Paint, engraving, cloth or light | Choose based on silhouette, parallax, screen size and motion. Use a material strip or purpose-made UV workflow for surface marks. Separate moving components | Do not assume the static exporter carries UVs, a rig, dynamics or a runtime shader |

### Sword decisions

Set heel and point independently. Place guard beyond the hand. Trace both edges of the main blade and look at the width function all the way to the point. Use closer stations near profile changes and fewer over straight spans. A station with top T, bottom B and half-depth D emits (X, qD, T + f(B − T)) for each ordered pair (f,q). Match the point order between successive rings. Bridge corresponding edges with quads. Close the ends. Material indices can follow each strip. For a double edge, use two thin edges and a central ridge. For a single edge, preserve the thicker spine. Use the same surface function to seat inlays. A real production example used 61 rings of 16 points, giving 960 side quads plus two caps. Its density belongs to that curve.

### Spear decisions

Plan the butt, free lower shaft, grip or two hand zones, exposed shaft, socket and head as distinct regions. Choose the balance and hand offsets from the pose. Revolve the shaft with optional elliptical sections, then loft or pierce the head and taper each axial end. Keep the heel recognizable from the player camera. When the owner selects one head and another butt, construct their actual transition. Do not simply stretch a sword. For an X braid, phase two curves through depth at each crossing. For a twisted haft, sample maximum width outside the grip. Check both hands across the entire sliding interval and the heel during thrusts and turns.

### How the method varied in real work

- A curved sword used analytic quadratic edges, a tapered hollow-ground section, crossed silk and separate two-sided inlays. Its paired spear used a turned pole and tapered open plates.
- A botanical saber used a curved grip and sculpted petal fan. Its corresponding spear combined the selected head and a different pointed eyelet heel with interwoven stems. The design choice survived even when an illustrative pose was unavailable.
- A moon-themed pair used section intersections, surface seating, through-openings and depth-bent hanging strips. A separate sculpted spirit carried animation.
- A hooked spear used a measured profile, custom lofts, constrained tessellation and layered leaves. A fitting revision slimmed the twist and reduced the overall length. A correct central grip alone had hidden the perceived bulk.

These are construction decisions, not shape presets. The full custom programs and project art are not required to use the tools.

## 5 · Construct the model

Work in one clean source folder per weapon. See TOOLS.md for the executable path. Use layered construction and preserve editability. Start with steel, grip, shaft, guard/socket and opposite end. Inspect broadside and edge views against the locked profile. Add bevels, wrap, trim and jewels only after the proportions work. Give significant parts descriptive names. Store guides separately. Use consistent winding, real side walls, closed ends and correct region assignments.

Reuse the library for predictable shapes. Author custom ring arrays or full geometry for special profiles. Change the generator when a shape needs a new procedure. Hand edits are valid. Identify the resulting .blend as authoritative and archive any non-reproducible steps. Evaluate modifiers before counting or comparing.

## 6 · Inspect, revise and prove

- Run fit on the saved mesh before and after significant changes. Open both silhouette rows. Check the hand axis, length, tip, guard, opposite end and edge thickness. Compare with the approved artwork at equal scale.
- Inspect colored, unlit, grey wire and reverse views. Orbit the first prototype. Examine tiny edges, normals, self-intersection, open spaces and contact under perspective. Per-solid manifold checks allow intentional overlap between solids. They cannot detect every visible defect.
- If two colors flicker, inspect coincident faces on both sides and repeat the same view with effects disabled. One guard overlapped its collar at equal depth. Tapering the buried part from 12 to 10 mm half-depth, along with the trim, eliminated the color conflict in 246 sampled views. Use the necessary difference for your own construction.
- If dense, inspect the triangle budget by family. Reduce tiny circumferences and nearly straight subdivisions first. Preserve curvature, seams, holes and the silhouette. A closed mesh requirement rules out deleting caps at random. Test reduced versions at actual camera distance. Profile the combined rendering cost separately.
- Save a corrected revision, reopen in two clean background processes, compare both binary exports, validate the package and test it in the target host. Return a verified artifact and an honest gap list. Keep the accepted baseline available.
