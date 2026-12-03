# To do

What is left before Wano Bot is a robot anyone can build. Each block gives the context, then the questions to answer or the work to do.

Prices were read on the web on 3 December 2026. They are indications: check them before ordering. **Do not buy or machine anything before sections 1 to 3 are answered.**

## Where we are

The design is a digital model: 102 printed parts, 95 heat-set inserts, metal parts, URDF and MuJoCo. It was reviewed twice on the geometry. Nothing has been printed or built. The simulated robot weighs about 63 kg, with estimated masses.

## 1. Choose the column (most urgent)

It lifts the beam, both arms and the tray: roughly 29 kg plus the load, off-centre when the arms reach out. The design needs 500 mm of travel. The column blocks the top and bottom plates, the masses, the wiring and the price.

| Option | What we know | Price | Link |
| --- | --- | --- | --- |
| "E6" (drawn today) | Three square tubes of 118, 108 and 100 mm, named after the YOR robot. Our files do not record a supplier or a licence | Unknown | [YOR paper](https://arxiv.org/abs/2602.11150): it uses a standing-desk column; its table seems to give $165 plus $10 for the controller (not confirmed) |
| LINAK DL4S | 675 mm of travel, 560 mm built-in height, 700 N push, 0 N pull, 38 mm/s, 10 % duty cycle, mains powered | €259.48 with control box, cables and hand switch | [LinearDirect](https://lineardirect.eu/en/Linak-DESKLINE-set-of-1-lifting-column-DL4S-stroke-675-mm-up-to-700-N/DL4-0001-0001-DE-1S) |
| LINAK DL2 | 2,500 N, 20 mm/s, two stages | On request | [LINAK](https://www.linak.com/products/lifting-columns/dl2) |

- [ ] Which column?
- [ ] If E6: who makes it, and may we publish its shape?
- [ ] What bending moment does it accept with both arms stretched out? A desk leg is rated for a vertical load.
- [ ] Can it run from the robot's battery, and how does software command it?
- [ ] Does it hold its height with the power off?
- [ ] What do its real mounting holes look like? Redraw both plates from them.

## 2. Choose wheels and motors

Three 4-inch omni wheels, drawn from LeKiwi, a much lighter robot. Motors are only reserved volumes of 44 × 55 × 47 mm.

| Option | Load per wheel | Price | Link |
| --- | --- | --- | --- |
| VEX 4-inch, as in LeKiwi | To check | $9.99 in the LeKiwi list | [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi) |
| Studica 100 mm | 20 kg | $27.99 | [Studica](https://www.studica.com/studica-robotics-brand/100mm-omni-wheel) |
| Nexus 4-inch aluminium | 30 kg | $68 | [SuperDroid](https://www.superdroidrobots.com/shop/item.aspx/4-inch-nexus-robot-double-aluminum-omni-wheel-w-bearing-rollers/1357) |

At 63 kg, each wheel carries about 21 kg at rest, more when the arms reach out. 20 kg wheels are not enough.

- [ ] Which wheel, with which safety margin?
- [ ] Which motor: torque, speed, encoder, brake, interface?
- [ ] Maximum speed, slope and step height?
- [ ] Do motor and wheel fit the reserved volume? If not, redraw the mounts.
- [ ] Reduce the weight first? See section 4.

## 3. Choose power, safety and electronics

The [reBot arms](https://www.seeedstudio.com/reBot-Arm-B601-RS-Bundle-p-6898.html?utm_source=wanorobotics.com&utm_medium=github&utm_campaign=wano-bot) need 48 V, 15 A each. The volume reserved for the battery is 182 × 105 × 45 mm. A 24 V 20 Ah LiFePO4 pack is listed around [$360 to $370](https://www.bioennopower.com/products/24v-20ah-lfp-battery-black-pvc-pack-charger), and one listing gives about 224 × 119 × 175 mm: it would not fit.

- [ ] Which voltage: 24 V with a converter, or 48 V?
- [ ] How long must the robot run, and what do the arms draw on average?
- [ ] Which battery, with which dimensions? Redraw the lower box around it.
- [ ] Where is the emergency stop, and what does it cut? It must be a hardware cut-off.
- [ ] Which computer? The reserved volume is 124 × 138 × 52 mm.
- [ ] Draw the wiring diagram, fuses and charging.

## 4. Choose the carrier plate

| Material | Mass | Effect |
| --- | --- | --- |
| Steel, 10 mm | 13.5 kg | Lower centre of gravity, heavier on the wheels |
| Aluminium, 10 mm | 4.6 kg | Lighter; threads need inserts or more depth |

- [ ] Steel or aluminium? Decide with the stability results of section 6.
- [ ] Ask a workshop for a quote (laser or milling, M3 to M10 holes and taps).

## 5. Choose the tray

The frame fits an IKEA KONCIS tray (900.990.54). We do not publish IKEA's model.

- [ ] Keep it as a part to buy, or draw our own tray?
- [ ] Maximum load?
- [ ] Replace the tray in the 3D model and film of the website before the repository is public.

## 6. Check on the computer

- [ ] Stability: tipping with the column up, arms out, braking and turning.
- [ ] Collisions over the whole travel of the column and both arms.
- [ ] Strength: rails (323 mm cantilever), plate, column plates, printed bosses.
- [ ] Dimensioned drawings and DXF of the metal parts (redo after section 1).
- [ ] Bill of materials with prices, marking what is still open.

Known prices so far:

| Part | Quantity | Price | Link |
| --- | --- | --- | --- |
| reBot Arm B601-RS, assembled with gripper | 2 | $1,799 each, without power supply | [Seeed Studio](https://www.seeedstudio.com/reBot-Arm-B601-RS-Bundle-p-6898.html?utm_source=wanorobotics.com&utm_medium=github&utm_campaign=wano-bot) |
| Power adapter kit for the arm | 2 | $79 each | Same page |
| RealSense D435 | 1 | $339.99 to €536.83 before tax | [Staples](https://www.staples.com/intel-realsense-d435-2mp-depth-camera-82635awgdvkprq/product_IM12GW462), [RS](https://de.rs-online.com/web/p/tiefenkameras/1720981) |
| Heat-set inserts M3 × 5.7, pack of 100 | 1 | To check | [3DJake](https://www.3djake.com/ruthex/threaded-insert-m3-100-pieces) |

## 7. Print and test

- [ ] Print `ceinture-01` and `ceinture-12`, fit the two inserts and screws, note the gaps.
- [ ] Print one colour inlay and its pocket, note the fit.
- [ ] Correct all parts with the measured gaps.
- [ ] Print the head: check supports behind the visor, magnets and access to the rear screws (2.5 mm ball-end key, 120 mm).
- [ ] Add an end stop to the camera cradle pins.
- [ ] Screw or clip the station rings, today glued.

## 8. Build the first prototype

- [ ] Order the chosen parts and measure them before machining.
- [ ] Follow [the assembly order](hardware/print/ASSEMBLY.md) and correct it.
- [ ] Weigh the parts and update the URDF and the MuJoCo model.
- [ ] Firmware for wheels and column.
- [ ] Teleoperation, then Wano Framework.
- [ ] First dataset.
- [ ] Illustrated assembly guide and safety page.
- [ ] Release `1.0.0`.

## 9. Contributing

The repository is read-only for now. The rules are still to be defined.

- [ ] Write `CONTRIBUTING.md`: how to report a problem, propose a change, and what we accept.
- [ ] Choose the strategy: who reviews, how a hardware change is tested, how decisions are made.
- [ ] Choose how contributors agree to the licences (DCO or CLA).
- [ ] Say how to propose a CAD change: which source format, which checks, which pictures.
- [ ] Issue and pull request templates, labels, first good tasks.
- [ ] Code of conduct and security policy.
- [ ] Where people talk: issues, discussions or Discord.

## 10. Publication

- [ ] Review the licences and third-party parts.
- [ ] Legal name of the copyright holder in [LICENSE](LICENSE).
- [ ] Publish the native Fusion archive with a release.
- [ ] Tag `v0.1.0`.
