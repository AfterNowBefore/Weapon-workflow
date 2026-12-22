# Validation record

## Existing weapons

The original per-design generators ran against clean starter scenes. The corrected sword also received its guard adjustment. Each saved model went through the portable fit, two independent exports and package verification. For all seven, the exported BWK1 bytes matched the archived reference hash. Metrics, part count and attachment coordinates matched too.

| Family | Class | Parts | Exported vertices | Triangles |
| --- | --- | ---: | ---: | ---: |
| Daylily | Sword | 70 | 9,872 | 13,320 |
| Daylily | Spear | 45 | 12,294 | 12,416 |
| Inari | Sword | 273 | 18,990 | 18,340 |
| Inari | Spear | 573 | 33,007 | 35,388 |
| Moon Rabbit | Sword | 240 | 49,338 | 42,796 |
| Moon Rabbit | Spear | 408 | 93,496 | 81,706 |
| Gilded Shrike | Spear | 67 | 57,471 | 44,408 |

[Original comparison data](tests/reference-results.json) lists the hashes and dimensions. These numbers describe the rigid bodies and are not budgets. The project-specific recipes and source art remain with their owner. Matching the original export required those exact inputs. This test establishes that the shared mesh workflow handled different construction techniques. It does not show that applying a prompt to a picture uniquely determines a model.

## Tests the recipient can run

Use Python 3.12.10 and Blender 5.1.1. Point BLENDER to the executable if needed. Run from the extracted directory with a fresh destination.

```sh
python -I -B tests/smoke.py ../weapon-check-01
```

The test uses the shared templates to build two independent engineering fixtures. One samples a curved side drawing, the other extrudes an open head with real inner walls. Both run init, silhouette and color SVG export, model, fit, repeated build, verify and four orthographic proof images. It checks refusal to build without a recorded decision, refusal to overwrite an editable model and rejection of a corrupted disposable export. Inspect the resulting test-sword and test-spear folders. The fixtures cover the API. They are deliberately simple and lack the design work required of a finished weapon.

The local tests used Windows x64. No Unity runtime, real combat, profiling or third-party agent was part of this portability test. A recipient may obtain different floating-point output with a different Blender build. Compare the repeat exports generated on that machine and the measurements before diagnosing an art difference.
