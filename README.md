# Dawn dry spacecraft surrogate

[Assembly STEP](cad/exports/dawn_assembly.step) · [Published specifications](references/spacecraft_specifications.md) · [Model assumptions](references/modeling_assumptions.md)

Five separate solids represent the bus, two root supports and two continuous flexible plates. The default span is 19,700 mm and dry mass is 747.1 kg. This is an engineering starting geometry for a deployed spacecraft.

## Regenerate

From the project root with the existing Python 3.10 environment, run

```sh
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python cad/generate_spacecraft.py
```

Edit [parameters.json](cad/parameters.json) and rerun the second command. Dimensions and offsets are in mm. Mount length sets the gap filled between bus and plate. To keep the reference span, set each mount length to half the difference between span and bus length, minus one wing length. The generator reports deviations from published values so deliberate variants are possible. Keep the mounts inside the bus faces and leave positive residual bus mass.

Each run replaces the six STEP files in cad/exports and both CSVs in references. It checks native and reimported shapes, box dimensions, centers, volumes, assembly labels and body count, all ten body pairs for overlap, four contact areas and dry mass closure. Invalid geometry or inconsistent mass raises an error. Use the files only after a successful run.

## Import into ANSYS Mechanical

1. In Workbench, use the Geometry cell's Import Geometry command and browse to cad/exports/dawn_assembly.step. Use millimeters. Keep separate solids and avoid merging or sharing topology across movable interfaces. See [ANSYS STEP support](https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/ref_cad/cadSTEP.html).
2. Open Model and check for five bodies. In increasing X order expect left_solar_array, left_mount, spacecraft_bus, right_mount, right_solar_array. Check the overall span and plate thickness. If a translator loses labels, use this order or import the five individual files together at their saved coordinates in a geometry editor. Avoid duplicating the assembly.
3. In Engineering Data, enter [equivalent properties](references/material_properties.csv) with the listed units. Assign the bus rigid stiffness behavior and its equivalent density. Keep the wings flexible. STEP carries geometry, so update the material assignments after parameter changes. Compare body masses with [mass_budget.csv](references/mass_budget.csv). Do not add the full spacecraft mass to the bus.
4. Review Connections at the two bus ends and two plate roots. Coincident faces establish geometry only. Scope contact to the overlapping patches or define joints for the intended motion. Remove conflicting automatic bonds where a joint is used. The intended drive axis is parallel to X through the configured offsets.

Verification uses CadQuery/Open CASCADE STEP reimport. ANSYS import and solver behavior have not been tested. The fea, dynamics and control folders are reserved for future work.
