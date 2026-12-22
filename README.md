# Weapon-workflow
Agentic weapon creation workflow using python and blender. Have only tested with astra 6.3 extra and Neon extra. 



Weapon Workflow · Agent handoff

Give the entire extracted folder to the agent with the weapon idea, an image or a previous revision. The agent designs the geometry for that request, runs the build, inspects the results and returns an editable weapon. A supplied image is enough to start.
Message to give the agent

    Read AGENTS.md in this folder and follow the full weapon workflow for my request below. Handle the planning, source files, Blender modeling, measurements, review images, repeat export and verification. Use the supplied tools and write whatever geometry code this design needs. Keep each weapon independent. Respect the current design approval and tell me what you actually tested. If I attach an approved build target, use it immediately.

    My request is [describe the weapon here, or attach my reference and state whether it is a design direction or approved for construction].

What travels with the folder
Entry 	Purpose
AGENTS.md 	Operating instructions, decision points and completion criteria
REQUIREMENTS.md 	Software, input checklist, missing information and original size rules
WORKFLOW.md 	Choosing silhouettes, measuring art, planning unseen depth, surface construction, critique and revision
TOOLS.md 	Commands, data formats, modeling API, inspection and troubleshooting
GAME.md 	Engine mapping, materials, fitting, motion, effects and performance checks
VALIDATION.md 	Original production comparisons and portable smoke tests
templates 	Per-weapon generator, drawings, geometry inputs, design and handoff records
sheet.py · weapon.py · lib 	Offline design boards, Blender creation, validation, proof images and export
Minimum setup

Use a file-capable coding agent, Python 3.12 and Blender 5.1.1. An image-capable agent should inspect both reference and result. No Unity project, API credentials or additional Python packages are required for the static mesh. To test an engine fitting, supply the target scene and mount information.

The core process is reusable. A new design requires new outlines, sections and depth choices. This release contains the tools, two automated test fixtures and the numerical comparison record. It excludes original game assets, character models and project-specific runtime code. No installation scripts or network access are needed.
