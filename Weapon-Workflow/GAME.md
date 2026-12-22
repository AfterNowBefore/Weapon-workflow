# Game handoff and review

The agent owns the engine review when a compatible target and access are provided. The package stops at a verified static export when they are absent.

## Import contract

**Editable Blender source.** Metric, local +X forward, +Z up, +Y thickness. One world metre equals 1,000 construction millimetres. Anchor empties are available in the .blend. Visible geometry may consist of many independent closed solids. Export evaluates modifiers, takes world transforms into account, checks volume and winding, triangulates, and splits vertex records by position, corner normal and region.

**weapon.glb.** Standard static interchange. Uses metres and glTF Y up. For a Blender point (x,y,z), the preview position is (x,z,−y). The file uses one mesh with material primitives and approximate metallic/roughness colors. It does not include game-specific motion, the anchor empties, light controller, painted UV workflow, damage logic or collision. Recreate attachment points using layout.json or the source scene. Imported vertex counts and draw calls can differ by importer. Verify the target's coordinate conversion before applying a second rotation.

**body.bwk and layout.json.** The original custom mesh format, suitable when writing an adapter for the same convention. BWK1 maps Blender (x,y,z) to (−z,x,y), applies correct normals and winding, and stores a 12-byte little-endian header with four ASCII magic bytes BWK1, uint32 vertex count and uint32 index count. Each 28-byte record contains float32 position XYZ, float32 normal XYZ and uint32 region ordinal. A flat uint32 triangle index array follows. In layout.json, first and count are offsets in **indices**. Divide count by three to get triangles. Anchors use the same BWK1 axes. To convert an anchor (a,b,c) from this file to the GLB convention, use (b,−a,−c).

The original runtime combined geometry into a single renderer with a region palette. Region ordinal selected the finish. A normalized axial coordinate from heel to point drove a glint or pulse. The metadata alone does not create that shader. For a generic host, use the GLB materials or implement that lookup. Other historical families had their own adapters, such as procedural water, wing fire, cloth, ink creatures and custom trails. Keep unfamiliar adapters, preset behavior and emitters separate. Never replace the user's existing gear integration just to fit the portable format.

## In-engine sequence

1. Identify the actual hand socket and weapon reference. Record the local transform, parent scale, facing, rendering layers, asset units and visibility state. Attach at Grip. Cancel only a demonstrated duplicate mount multiplier. Leave character proportions, animations, hitboxes and attack reach alone unless explicitly requested.
2. Use an isolated fitting scene. Preserve gear, prior edits, production assets and active sessions. Equip and restore each class independently. Keep unrelated effects enabled. Test the weapon plain first, then with its own light. Check original, custom, swapped and restored at matched poses.
3. Capture the full weapon, front, rear, gameplay and a complete orbit. Inspect the blade end-on, hand placement, seams, rear-facing trim and both ends. Compare the same frame from the same camera. Re-test at least one other outfit where available.
4. Check idle, guard, attacks, recovery, dash, second-hand travel, cloth, hair and hem contacts. Test swaps paused and moving, restart, retry, return to stock, missing references, duplicate scales and detached effects. Record any limitations of a short action trace separately from a full fight.
5. Use named local anchors for trails and ornaments. Specify emitter origin, direction, size, occlusion, loop period, per-weapon phase, hold, replay, scrub, recolor, reset and teardown. Keep intentional flexible elements or flying spirits on separate meshes. Check effects from multiple perspectives, including silhouettes against light and dark scenery. For a flicker, isolate rigid surfaces and transparent effects before editing the shader.
6. Compare frame time against original gear at the real resolution and camera with recording off. Include vertex splits, draws, shadows, transparent overdraw and effects. A triangle count alone is not a performance verdict. Set per-platform LOD thresholds from actual on-screen coverage. Review visible transitions.
7. Return the exact tested revision, setup and evidence. Name separately any missing shader, motion, engine test, profiling or owner acceptance. Keep the previous version available.
