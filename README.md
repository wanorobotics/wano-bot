<p align="center">
  <a href="https://wanorobotics.com/bot"><img src="media/banner.jpg" alt="Wano Bot, an open-source dual-arm mobile robot with a lifting column, by Wano Robotics" width="100%"></a>
</p>

<p align="center">
  <img alt="status: beta" src="https://img.shields.io/badge/status-beta-b9d51e?style=flat-square&labelColor=1d2619">
  <a href="LICENSES/CERN-OHL-W-2.0.txt"><img alt="hardware: CERN-OHL-W 2.0" src="https://img.shields.io/badge/hardware-CERN--OHL--W%202.0-b9d51e?style=flat-square&labelColor=1d2619"></a>
  <a href="LICENSES/Apache-2.0.txt"><img alt="software: Apache 2.0" src="https://img.shields.io/badge/software-Apache%202.0-b9d51e?style=flat-square&labelColor=1d2619"></a>
  <img alt="simulation: MuJoCo" src="https://img.shields.io/badge/simulation-MuJoCo-b9d51e?style=flat-square&labelColor=1d2619">
  <img alt="model: URDF" src="https://img.shields.io/badge/model-URDF-b9d51e?style=flat-square&labelColor=1d2619">
</p>

<p align="center">
  <a href="https://wanorobotics.com/bot">Website and 3D demo</a> ·
  <a href="hardware/print/ASSEMBLY.md">Assembly</a> ·
  <a href="hardware/print/PARTS.md">Parts</a> ·
  <a href="TODO.md">To do</a> ·
  <a href="README.fr.md">Français</a>
</p>

# Wano Bot: an open-source, low-cost dual-arm mobile robot that can reach up high

**Wano Bot is an open-source mobile manipulator**: a wheeled robot with **two arms**, a **lifting column** that raises the arms by 500 mm, and a **tray** to carry things. It reaches from a drawer to a high shelf, for kitchens, homes, labs and research.

It is meant to be **affordable and easy to build**. Most of the robot is **bought ready-made** (arms, column, wheels, depth camera, aluminium profile), and the rest is **3D printed** on an ordinary 256 mm printer and held with M3 screws in heat-set inserts.

> **Beta, in the lab.** The design exists as a digital model, a simulation and a rendered demonstration. No physical prototype has been built yet: do not order parts from this repository for now.

<table>
  <tr>
    <td width="50%"><img src="media/face.jpg" alt="Two robot arms and the face of the dual-arm robot"></td>
    <td width="50%"><img src="media/column.jpg" alt="Mobile robot with its lifting column raised"></td>
  </tr>
  <tr>
    <td width="50%"><img src="media/base.jpg" alt="Triangular omnidirectional robot base on three wheels"></td>
    <td width="50%"><img src="media/arm.jpg" alt="Close-up of the reBot Arm B601-RS on the robot"></td>
  </tr>
</table>

## Why Wano Bot

- **Two arms**: one opens the cabinet, the other picks up and puts away. Two 6-axis **[reBot Arm B601-RS from Seeed Studio](https://www.seeedstudio.com/reBot-Arm-B601-RS-Bundle-p-6898.html?utm_source=wanorobotics.com&utm_medium=github&utm_campaign=wano-bot)**, themselves [open source](https://github.com/Seeed-Projects/reBot-DevArm). Buy them there.
- **It reaches up high**: a telescopic column adds 500 mm, so the same robot works at a drawer and at a wall cabinet.
- **It moves in every direction**: three omnidirectional wheels on a compact triangular base.
- **It carries**: a removable tray behind the shoulders.
- **It sees**: a RealSense D435 depth camera.
- **Off-the-shelf first**: arms, column, camera, wheels and beam are parts you can order.
- **Made for home 3D printers**: the robot is split so that every rigid part fits a standard 256 mm desktop printer. No industrial machine for the printed parts. One single size of heat-set insert, and separate parts for each colour. Only the soft seal is larger: print it in sections or buy a foam one.
- **Ready for robot learning**: URDF and MuJoCo model for simulation, teleoperation, imitation learning and vision-language-action models.

| | |
| --- | --- |
| Type | Mobile manipulator, bimanual, holonomic base |
| Arms | 2 × reBot Arm B601-RS, 6 axes and gripper |
| Lift | 500 mm of travel |
| Base | Triangular, 3 omnidirectional wheels |
| Camera | RealSense D435 |
| Mass | About 63 kg in simulation (estimated) |
| Price | Not final. Arms, their power supplies and the camera are about $4,100 today; the column starts around €260. Details in [TODO.md](TODO.md) |

## 102 parts to print, on a home 3D printer

The large covers are cut where it makes sense: along existing seams, behind other parts or where the colour changes. Each joint has its bosses, screw holes and inserts. The longest rigid part is 234 mm.

<p align="center"><img src="media/exploded.jpg" alt="Exploded view of the 3D printed parts of the Wano Bot robot" width="100%"></p>

<p align="center"><img src="media/joint.jpg" alt="Two 3D printed parts joined with M3 screws and heat-set inserts" width="70%"></p>

<details>
<summary>Head and beam cover</summary>
<br>
<img src="media/parts-top.jpg" alt="Head and beam cover">
</details>

<details>
<summary>Lid and lower box</summary>
<br>
<img src="media/parts-lid.jpg" alt="Lid and lower box">
</details>

<details>
<summary>Belt</summary>
<br>
<img src="media/parts-belt.jpg" alt="Belt">
</details>

<details>
<summary>Panels, guards and stations</summary>
<br>
<img src="media/parts-panels.jpg" alt="Panels, guards and stations">
</details>

<details>
<summary>Colour parts</summary>
<br>
<img src="media/parts-colour.jpg" alt="Colour parts">
</details>

Every file is in [`hardware/print/stl`](hardware/print/stl); how it all fits together is in [ASSEMBLY.md](hardware/print/ASSEMBLY.md).

## Try it in simulation

```sh
git clone https://github.com/wanorobotics/wano-bot.git
cd wano-bot/description
pip install mujoco
python -m mujoco.viewer --mjcf=wano_bot.xml
```

## Progress

| Step | Status |
| --- | --- |
| Mechanical design (Fusion) | 🚧 In progress |
| STEP export of our parts | ✅ Done |
| Printable parts: cut, heat-set inserts, STL (not printed yet) | 🚧 In progress |
| Machining files (DXF, drawings) | ⬜ To do |
| Bill of materials with prices | ⬜ To do |
| Kitchen demonstration (rendered film, 3D model) | ✅ Done |
| URDF of the whole robot (estimated masses) | ✅ Done |
| MuJoCo simulation | ✅ Done |
| Electronics and wiring | ⬜ To do |
| Firmware | ⬜ To do |
| First physical prototype | ⬜ To do |
| Assembly guide | ⬜ To do |
| Teleoperation and Wano Framework integration | ⬜ To do |
| Datasets and trained models | ⬜ To do |


What is left, and the choices to make: [TODO.md](TODO.md).

## Folders

| Folder | Content |
| --- | --- |
| [`hardware`](hardware) | STEP files, STL to print, assembly |
| [`description`](description) | URDF and MuJoCo model |
| [`electronics`](electronics) | Wiring, power, emergency stop (to come) |
| [`firmware`](firmware) | Wheels and column (to come) |
| [`software`](software) | Teleoperation, Wano Framework (to come) |
| [`simulation`](simulation) | Scenes (to come) |
| [`datasets`](datasets) | Links to datasets (to come) |
| [`docs`](docs) | Guides (to come) |

## Questions

**Can I build it today?** Not yet. The column, wheels and battery are still to be chosen: see [TODO.md](TODO.md).

**Can I use it commercially?** Yes, under the licences below. If you distribute a modified version of our hardware, publish your changes.

**Is it like Mobile ALOHA, AlohaMini, AhaRobot, XLeRobot or YOR?** It belongs to the same family: open-source mobile robots with two arms, for manipulation and robot learning. It is an independent project. Its base concept is inspired by AlohaMini.

## Versions, licence, credits

- Releases follow `MAJOR.MINOR.PATCH`: [VERSIONING.md](VERSIONING.md), [changelog](CHANGELOG.md).
- Hardware: [CERN-OHL-W-2.0](LICENSES/CERN-OHL-W-2.0.txt). Software: [Apache-2.0](LICENSES/Apache-2.0.txt). By folder: [LICENSE](LICENSE).
- Sources and licences of third-party parts: [THIRD-PARTY.md](THIRD-PARTY.md). The arms shown are designed and sold by [Seeed Studio](https://www.seeedstudio.com/reBot-Arm-B601-RS-Bundle-p-6898.html?utm_source=wanorobotics.com&utm_medium=github&utm_campaign=wano-bot).
- Pictures, backgrounds and 3D model to talk about the robot: [media kit](media/kit).

<sub>Keywords: open-source robot, low-cost robot, affordable mobile manipulator, dual-arm robot, bimanual robot, two-arm robot, home robot, kitchen robot, household robot, service robot, lifting robot, robot with elevating column, omnidirectional robot, holonomic base, 3D printed robot, desktop 3D printer, home 3D printing, FDM, DIY robot, robot learning, imitation learning, embodied AI, physical AI, VLA, teleoperation, LeRobot, MuJoCo, URDF, reBot Arm B601.</sub>
