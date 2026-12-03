# How the parts go together

**Status: digital design, not printed yet.** Print one joint and one insert test before the rest. Reviewed once on the geometry (clashes, inserts, screw paths); nothing has been built.

## Rules

| Subject | Choice |
| --- | --- |
| Printer | 256 x 256 x 256 mm; every part stays under 245 mm (except the seal) |
| Insert | One reference: heat-set insert M3 x 5.7, outer diameter 4.6 mm (95 of them) |
| Insert hole | 4.0 mm, blind, 6.7 mm deep (insert + 1 mm), no chamfer |
| Wall around the hole | 1.6 mm minimum, checked on all inserts |
| Screw clearance | 3.4 mm for M3 |
| Gap between two cut faces | 0.2 mm |
| Tightening | 0.4 N·m at most in a printed boss |
| Colour inlays | Drawn at the size of their pocket: set about -0.1 mm horizontal expansion, then glue |

## Fasteners

| Where | Screw | Number |
| --- | --- | --- |
| Between two halves (bosses) | M3 x 12 | 48 |
| Belt + plate + panel | M3 x 20 | 20 |
| Plate + front guard | M3 x 16 | 2 |
| Stations on the belt, top | M3 x 30 + washer | 12 |
| Tall stations on the guards, bottom | M3 x 8 | 3 |
| Front cover, from below | M3 x 8 | 6 |
| Head on the rear cover, from below, at the bench | M3 x 8 | 4 |
| Rear cover on the arm clamping plates (already tapped M3) | M3 x 10 | 4 |
| Lid + spacer, into the plate (tapped M5) | M5 x 75, button head | 3 |
| Column foot + plate, into the steel beams (tapped M10, 25 deep) | M10 x 35 | 4 |
| Plate, into the steel beams (tapped M6) | M6 x 20 | 4 |
| Plate, into the motor mounts (tapped M5) | M5 x 20 | 6 |
| Camera bracket on the beam (T-nuts), countersunk | M5 x 20 | 4 |
| Rails on their saddles (rivet nuts M5 in the rail) | M5 x 12 | 4 |
| Lower box, from below, into the plate (tapped M4) | M4 x 10 | 6 |
| Visor | Magnets 6 x 2, four pairs, glued | 8 |

Tapped holes are drawn at their drill size: 4.2 for M5, 5.0 for M6, 8.5 for M10, 3.3 for M4.

## Where the parts are cut, and why

- **Cross-beam cover**: a rear U that slides on from behind and a front cover, each in three. It used to be a closed tube, impossible to fit.
- **Head**: between the rear chevrons and the temple inlays. A bulkhead behind the face carries the visor.
- **Belt**: at the six stations, which bridge the opening, and once between two stations.
- **Panels**: mid-length, with one screw low on each cut.
- **Lid**: eight parts cut beside the hatch and the mast.
- **Lower box**: between the electronics and the battery.
- **Inner skirt**: removed; the panels fix straight to the plate.

## Order

1. Plate, steel beams, motor mounts, motors and wheels.
2. Lower box assembled at the bench with battery and electronics, then screwed from below.
3. Column and its foot. Upper compartment.
4. All inserts, at the bench.
5. Belt pairs at the bench. Seal on the panels; panels from below, belt from above, screws from above.
6. Stations, sensor bracket.
7. Lid assembled upside down at the bench, spacers in place, **slid over the column before the beam**, three M5, lime caps.
8. Top column plate, beam, camera bracket, saddles and rails.
9. Arms on their soles, soles on the beam, tie rods (cut 2 mm shorter), clamping plates.
10. Rear cover at the bench with the head on it; slide on from behind **before the tray frame** and after the camera bracket, whose screws go in from below; four M3 from behind.
11. Tray spacers and frame.
12. Front cover: tongue under the top, six screws from below. Camera cradle. Visor.

The lid cannot come off once the beam is mounted: lift it along the column for servicing.

## Tools

- Head, rear upper screws: 2.5 mm ball-end key, 120 mm, through the face.
- Belt lower screws and side-panel joints: bent key only. Belt 04 and 07 inserts: fine soldering tip.

## Still open

- Column, wheels, motors and arm interfaces are third-party or placeholders: to be checked on the real parts.
- Wheel-arch edges of the panels are sharp.
- Camera cradle pins have no axial stop; station rings and caps are glued; the seal is glued.
- The right station takes either the QR reader or `graphite-cache-station-06`.
- The M3 taps in the clamping plates are drawn as one 126 mm hole: make two blind holes of 8 mm.
- Strength, tolerances and tool access have not been tested.
