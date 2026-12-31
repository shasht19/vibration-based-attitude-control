"""Generate and round-trip check a dry, deployed Dawn surrogate."""
import csv
import json
from itertools import combinations
from math import isclose, isfinite, prod
from pathlib import Path

import cadquery as cq

HERE = Path(__file__).resolve().parent
OUT = HERE / "exports"
REF = HERE.parent / "references"
DRY_KG = 747.1
SPAN_MM = 19700


def require(condition, message):
    if not condition:
        raise ValueError(message)


def layout(p):
    """Return dimensions, center, mass and material key per box."""
    b, w, m = p["bus_mm"], p["wing_mm"], p["mount_mm"]
    mass = p["mass_kg"]
    for group in (b, w, m, mass):
        for key, value in group.items():
            require(isfinite(value) and (key.startswith("offset") or value > 0), key)
    for mat in p["elastic_assumptions"].values():
        require(0 < mat["E_MPa"] < float("inf") and -1 < mat["nu"] < 0.5,
                "Invalid isotropic properties")
    y, z = m["offset_y"], m["offset_z"]
    require(2*abs(y) + m["width"] <= b["width"] and
            2*abs(z) + m["height"] <= b["height"], "Mount outside bus face")
    residual = mass["dry"] - 2*(mass["each_wing"] + mass["each_mount"])
    require(residual > 0, "No remaining bus mass")
    parts = {"spacecraft_bus": ((b["length"], b["width"], b["height"]),
                                (0, 0, 0), residual, "bus")}
    root = b["length"]/2 + m["length"]
    for side, sign in (("left", -1), ("right", 1)):
        parts[side+"_mount"] = (
            (m["length"], m["width"], m["height"]),
            (sign*(root - m["length"]/2), y, z), mass["each_mount"], "mount")
        parts[side+"_solar_array"] = (
            (w["length"], w["width"], w["thickness"]),
            (sign*(root + w["length"]/2), y, z), mass["each_wing"], "wing")
    return parts


def check(shape, spec):
    dims, center, _, _ = spec
    box = shape.BoundingBox()
    actual = (box.xlen, box.ylen, box.zlen, *shape.Center().toTuple())
    require(shape.isValid() and len(shape.Solids()) == 1, "Invalid solid")
    require(all(isclose(a, b, abs_tol=1e-5) for a, b in zip(actual, (*dims, *center))),
            f"Dimension or placement error {actual}")
    require(isclose(shape.Volume(), prod(dims)), "Volume mismatch")


def read_step(path):
    return cq.importers.importStep(str(path)).solids().vals()


def verify(parts, path):
    solids = sorted(read_step(path), key=lambda s: s.Center().x)
    names = sorted(parts, key=lambda n: parts[n][1][0])
    require(len(solids) == len(names), "Assembly solid count")
    step_text = path.read_text(errors="replace")
    for name, solid in zip(names, solids):
        check(solid, parts[name])
        require(name in step_text, f"Missing STEP label {name}")
    for i, j in combinations(range(len(solids)), 2):
        a, b = solids[i], solids[j]
        require(a.intersect(b).Volume() < 1e-5, "Solid overlap")
        if j == i+1:
            # Co-centered plate and mount cross sections, mount inside bus face.
            da, db = parts[names[i]][0], parts[names[j]][0]
            area = min(da[1], db[1])*min(da[2], db[2])
            face_a = cq.Workplane(obj=a).faces(">X").val()
            face_b = cq.Workplane(obj=b).faces("<X").val()
            require(isclose(face_a.intersect(face_b).Area(), area), "Interface mismatch")
    span = solids[-1].BoundingBox().xmax - solids[0].BoundingBox().xmin
    print(f"Verified {len(solids)} bodies, four contacts. Span {span:g} mm "
          f"(published difference {span-SPAN_MM:+g} mm)")
    return dict(zip(names, solids))


def report(parts, solids, p):
    with (REF/"mass_budget.csv").open("w", newline="") as mf, (
            REF/"material_properties.csv").open("w", newline="") as ef:
        masses, materials = csv.writer(mf), csv.writer(ef)
        masses.writerow(["component", "target_kg", "STEP_volume_mm3", "modeled_kg"])
        materials.writerow(["component", "equivalent_density_kg_m3", "E_MPa", "nu", "basis"])
        total = 0
        for name, (dims, _, target, kind) in parts.items():
            density = target / (prod(dims)*1e-9)
            volume = solids[name].Volume()
            modeled = density * volume * 1e-9
            total += modeled
            masses.writerow([name, target, round(volume, 5), round(modeled, 9)])
            mat = {} if kind == "bus" else p["elastic_assumptions"][kind]
            materials.writerow([name, round(density, 10), mat.get("E_MPa"), mat.get("nu"),
                                "rigid equivalent" if not mat else "assumed isotropic"])
        dry = p["mass_kg"]["dry"]
        require(isclose(total, dry), "Dry mass mismatch")
        masses.writerow(["total", dry, "", round(total, 9)])
        print(f"Dry mass {total:g} kg (published difference {round(total-DRY_KG, 6) + 0.0:+g} kg)")


def main():
    p = json.loads((HERE/"parameters.json").read_text())
    parts = layout(p)
    OUT.mkdir(exist_ok=True)
    assembly = cq.Assembly(name="Dawn")
    for name, spec in parts.items():
        dims, center, _, _ = spec
        body = cq.Workplane("XY").box(*dims).translate(center).val()
        check(body, spec)
        assembly.add(body, name=name)
        path = OUT/f"{name}.step"
        cq.exporters.export(body, str(path))
        single, = read_step(path)
        check(single, spec)
    path = OUT/"dawn_assembly.step"
    assembly.export(str(path))
    report(parts, verify(parts, path), p)


if __name__ == "__main__":
    main()
