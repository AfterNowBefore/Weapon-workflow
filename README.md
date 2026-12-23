**Weapon-workflow**

This workflow was designed strictly for Unity. No idea how the output will look with other engines. Will probably need custom shader. Does not include my custom shader at the moment, can upload if needed. 

Agentic weapon creation workflow using python and blender. Have only tested with Astra 6.3 extra, Neon extra, and Opus 5.6 (did not generate the reference images done by Astra / Neon).

**I have not tried with lower thinking, in another test for a similar type of creation I used Astra 6.3 high to very dis-satisfactory results and have not tried since.**

Blender models can be further optimized too.


**# Weapon Workflow · Agent handoff**

**Give the entire extracted folder to the agent with the weapon idea, an image or a previous revision.** The agent designs the geometry for that request, runs the build, inspects the results and returns an editable weapon. A supplied image is enough to start.
**
### Message to give the agent**

> Read AGENTS.md in this folder and follow the full weapon workflow for my request below. Handle the planning, source files, Blender modeling, measurements, review images, repeat export and verification. Use the supplied tools and write whatever geometry code this design needs. Keep each weapon independent. Respect the current design approval and tell me what you actually tested. If I attach an approved build target, use it immediately.
>
> My request is [describe the weapon here, or attach my reference and state whether it is a design direction or approved for construction].

**### What travels with the folder**

| Entry | Purpose |
| --- | --- |
| [AGENTS.md] | Operating instructions, decision points and completion criteria |
| [REQUIREMENTS.md]| Software, input checklist, missing information and original size rules |
| [WORKFLOW.md]| Choosing silhouettes, measuring art, planning unseen depth, surface construction, critique and revision |
| [TOOLS.md]| Commands, data formats, modeling API, inspection and troubleshooting |
| [GAME.md] | Engine mapping, materials, fitting, motion, effects and performance checks |
| [VALIDATION.md] | Original production comparisons and portable smoke tests |
| [templates] | Per-weapon generator, drawings, geometry inputs, design and handoff records |
| [sheet.py] · [weapon.py] · [lib] | Offline design boards, Blender creation, validation, proof images and export |

### Minimum setup

Use a file-capable coding agent, Python 3.12 and Blender 5.1.1. An image-capable agent should inspect both reference and result. No Unity project, API credentials or additional Python packages are required for the static mesh. To test an engine fitting, supply the target scene and mount information.

The core process is reusable. A new design requires new outlines, sections and depth choices. This release contains the tools, two automated test fixtures and the numerical comparison record. It excludes original game assets, character models and project-specific runtime code. No installation scripts or network access are needed.




**Examples**
---------------
**Astra 6.3 extra**
<img width="4872" height="3336" alt="omokage" src="https://github.com/user-attachments/assets/4a2928b2-964b-4808-ac35-0d50800272a7" />
<img width="4872" height="3336" alt="twin-eclipse" src="https://github.com/user-attachments/assets/196d1942-d1dd-4fd3-ab3d-5db5dc0d2260" />
<img width="4872" height="3336" alt="dragon" src="https://github.com/user-attachments/assets/4a96904c-2b95-4821-a071-9710754aa5cd" />
<img width="4872" height="3336" alt="phoenix" src="https://github.com/user-attachments/assets/55e1bf00-34a0-439c-8579-38dedb4fac24" />
<img width="4872" height="3336" alt="inari" src="https://github.com/user-attachments/assets/8e000996-d677-495a-8a7e-12dea6864931" />
<img width="4872" height="3336" alt="moon-rabbit" src="https://github.com/user-attachments/assets/0eca24b1-53b1-4abd-9ec2-32ec9e37b6cd" />


**Neon extra**
<img width="4872" height="3336" alt="daylily" src="https://github.com/user-attachments/assets/81ae555e-235f-4286-aff8-a2fda6a9b99d" />
<img width="4872" height="3336" alt="gilded-shrike" src="https://github.com/user-attachments/assets/a9045cda-658b-4b51-82e4-176897794ec2" />

**Opus 5.6 (references generated with Astra / Neon constructed by Opus)**
<img width="4872" height="3336" alt="bellspire-nightbloom" src="https://github.com/user-attachments/assets/cb0ec0ec-0465-4ba0-8ef8-fe687613ca74" />














