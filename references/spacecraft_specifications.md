# Dawn evidence and baseline selection

| Published quantity | Value | Source |
|---|---|---|
| Body length × width × height | 1.64 × 1.27 × 1.77 m | [NASA spacecraft facts](https://science.nasa.gov/mission/dawn/technology/spacecraft/) |
| Opposing wings, deployed tip to tip | 19.7 m | [PDS spacecraft record v1.3](https://pds.nasa.gov/ds-view/pds/viewContext.jsp?identifier=urn%3Anasa%3Apds%3Acontext%3Ainstrument_host%3Aspacecraft.dawn&version=1.3) |
| Individual wing envelope and approximate mass | 8.3 × 2.3 m, nearly 63 kg | [NASA spacecraft facts](https://science.nasa.gov/mission/dawn/technology/spacecraft/) |
| Dry and launch mass | 747.1 and 1217.7 kg | [PDS spacecraft record](https://pds.nasa.gov/ds-view/pds/viewContext.jsp?identifier=urn%3Anasa%3Apds%3Acontext%3Ainstrument_host%3Aspacecraft.dawn&version=1.3) |
| Launch xenon and hydrazine | 425 and 45.6 kg | [NASA spacecraft facts](https://science.nasa.gov/mission/dawn/technology/spacecraft/) |

The launch accounting closes at 747.1 + 425 + 45.6 = 1217.7 kg. Both propellants are excluded here. NASA also rounds the span to 20 m. The model uses the more precise 19.7 m figure common to NASA and PDS. The [NASA 3D resource](https://science.nasa.gov/3d-resources/dawn/) is a visual reference only. No dimensions were measured from its mesh.

## Construction and articulation

[Rayman et al., Acta Astronautica 58 (2006), pp. 608–610](https://science.nasa.gov/wp-content/uploads/2023/09/Dawn_overview.pdf) describe a cylindrical graphite composite load path surrounding the tanks. Equipment panels use aluminum faces and cores. Some other panels use composite skins over aluminum cores. The wings rotate about their long axes and carry triple-junction InGaP/InGaAs/Ge cells. This prelaunch description does not establish an equivalent elastic modulus for a whole wing.

[JPL DESCANSO Dawn report, electrical power subsystem, PDF p. 28](https://descanso.jpl.nasa.gov/DPSummary/090924dawn-FinalCorrex--update5G.pdf#page=28) describes five panels and one single-axis drive per wing. The model removes the panel boundaries and represents each drive and support by one solid.

[The Dawn Gravity Investigation at Vesta and Ceres (2011), Fig. 4 discussion, NASA NTRS](https://ntrs.nasa.gov/api/citations/20140010847/downloads/20140010847.pdf) reports 36.5 m² for the arrays. Rayman et al. give about 18 m² per wing. Filling both rectangular envelopes gives 38.18 m², about 4.6% above 36.5 m². This is geometric planform area only. The references do not establish identical area definitions.

## Unresolved flight properties

No verified dry center of mass, inertia tensor, structural gauges, wing laminate or core dimensions, homogenized elastic constants, joint stiffnesses, structural damping ratios or deployed natural frequencies were identified in the reviewed sources. The [mission overview](https://science.nasa.gov/wp-content/uploads/2023/09/Dawn_overview.pdf) discusses center-of-mass migration during operation. A fixed dry surrogate cannot capture that evolution. No numerical flight values for these properties are inferred here.
