# Equivalent model choices

All axes are local CAD conventions. The bus is centered at the origin. X follows the 1640 mm bus dimension and the wing span. Y follows the 1270 mm dimension and wing chord. Z follows bus height and plate thickness. Both wings lie flat at the same rotation angle. Left is negative X. The common Y and Z offsets translate both mounts and both plates together. The mount length sets the X stand-off.

## Derived geometry

Assigning the full NASA wing length to each plate leaves (19700 − 1640 − 2 × 8300)/2 = 730 mm on each side. This closes the envelope without establishing a flight shaft length. Each mount runs from |X| = 820 to 1550 mm. The tips reach |X| = 9850 mm. Mount ends touch the bus over 200 × 60 mm and the wing edge over 200 × 30 mm. These finite patches replace actual fittings and allow independent interface definitions. The rest of each root edge is free of the mount.

## Assumed parameters

- A 30 mm continuous solid plate gives an adjustable geometric thickness. The 200 × 60 mm rectangular connector spreads the attachment over part of the root. Neither section is measured.
- Use the approximate 63 kg wing figure entirely on each plate. Allocate 2 kg per connector from the remaining dry mass as a bookkeeping choice. The published wing mass boundary is uncertain. The residual bus represents all remaining hardware, including omitted appendages. Its mass is 747.1 − 126 − 4 = 617.1 kg. Changing any target recalculates this residual.
- The bus is a uniform rigid equivalent. Symmetry puts the baseline model mass center at the origin. Offsets change it. Uniform boxes do not preserve flight inertia.
- The wing and mount use provisional isotropic E values of 10 and 70 GPa and Poisson ratios of 0.30 and 0.33 respectively. These are independent trial inputs for a compliant plate and stiffer support material. No flight calibration is implied. Thickness changes bending stiffness even at fixed mass. Joint compliance, damping and interpanel hinges are unspecified.

## Accounting

1 m = 1000 mm. Multiply mm³ by 1e−9 for m³. Divide target kg by nominal box volume in m³ for equivalent kg/m³. Multiply this density by reimported STEP volume in m³ to verify mass. This tests geometry and allocation consistency only. It cannot validate stiffness, mode frequencies or mass distribution. The CSV uses MPa (N/mm²), with 1000 MPa per GPa and 1e6 Pa per MPa. Density in kg/mm³ equals kg/m³ times 1e−9.
