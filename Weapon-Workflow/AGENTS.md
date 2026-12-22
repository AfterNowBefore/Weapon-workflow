# Agent instructions · Weapon design and construction

Use this directory as a read-only tool kit. Your working project, designs and outputs belong in a separate writable directory. The assignment is to make the requested original weapon, using the process below. The test fixtures are for checking the installation. They are never starting meshes or a design catalogue.

## Before making anything

Read the user's latest request and examine any attached image, previous revision or approval. Read [Requirements](REQUIREMENTS.md), [Design and construction](WORKFLOW.md) and the relevant sections of [Commands and data](TOOLS.md). For an engine target also read [Game fitting](GAME.md). Locate Python and Blender. If you can run local programs, handle the commands and inspections yourself. Only run sources you have reviewed. Never install software, send files or modify another project on the user's behalf without authorization.

A single sentence, concept image or existing project is enough to start. Extract the brief yourself. Ask only for a decision that would materially affect the result. Keep assumptions visible. Preserve source art, previous exports, saved edits and active editor sessions.

## Decide where to enter

| What the user supplied | First action | Stop point |
| --- | --- | --- |
| Question about process | Explain or diagnose from evidence | No edits |
| Open creative request | Draw four different complete black shapes per requested class, all at one scale per class | Shape choice |
| Focused direction | Draw one focused option | Shape choice unless the target was already selected |
| Chosen shape or mix of parts | Draw a finished design with details, scale and unlit silhouette | Detailed art approval |
| Approved image explicitly given for construction, previous build approval, or direct prototype instruction | Reuse approval. Measure and plan the geometry | First verified model review |
| Revision | Identify authoritative source and reproduce the problem. Change the smallest relevant part | Compare before and after |
| Explicit art-only, geometry-only or full end-to-end instruction | Honor the scope and any authorization to pass intermediate gates | The user's stated endpoint |

Treat each sword and spear as its own decision. Save IDs such as S1–S4 and P1–P4 for one review round only. A shared theme permits different proportions and construction. Do not infer a spear design from approval of a sword. A response like “go” to a shown final design authorizes that design. A bare shape number selects a shape. Do not request an approval already given.

## Execution contract

1. Initialize one folder per weapon. Fill DESIGN.md using evidence and record the decision state. Keep the original request and measured versus inferred dimensions separate.
2. Design at the grip origin in mm. Save versioned 2D shapes and a color study. For existing approved art, reconstruct only the needed construction curves and keep the original as the visual target. Review complete ends and grip at the same scale. The shape must read with all lighting and particles removed.
3. Before building, write a per-part plan. Choose a real cross-section, taper, depth, mounting scheme, materials, and clearance for each part. Encode the decisions in the project's model.py, profiles.json, parts.json and weapon.json, or work directly in the editable starter. Use only the techniques that fit this design. Invent new procedures when necessary.
4. Build real closed solids. Run fit and views. Look at the images yourself. Check all axes, both ends, openings, grip contacts, accents, triangles and normal direction. Correct and recheck failures. Preserve the first snapshot. Reopen the saved file for review.
5. Run build with repeat export, then verify the printed revision directory. For a game request, test the actual host when provided. Use the checklist in GAME.md. If the host is unavailable, leave fitting and runtime as unverified. Do not claim combat or performance from a Blender screenshot.
6. Update HANDOFF.md. Deliver the editable project, its complete source inputs, measured output, colored and wire views, interchangeable GLB and verification report. Identify what was checked, what changed, known flaws, assumptions and the next decision. Keep explicitly requested stops.

## Definition of success

For new designs, fidelity comes from the approved silhouette, intentional depth, readable shapes, contact quality and the target game view. For an unchanged saved mesh, compare its exported bytes and measurements. An identical hash on repeated exports proves repeatability of that file. It cannot decide if the design looks right. Do not promise identical geometry from an unmeasured image alone.
