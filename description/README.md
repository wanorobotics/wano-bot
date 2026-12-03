# description

- `wano_bot.urdf`: whole robot, 29 links (wheels, column, two arms, camera, tray frame).
- `wano_bot.xml`: MuJoCo model. The three wheels are reduced to a planar base (x, y, yaw).
- `generate.py`: rebuilds both from the arm URDF.

Masses of the base, column and head are estimates. Arm meshes come from Seeed Studio's reBot Arm B601-RS (CERN-OHL-W-2.0), lightened to 6,000 faces each on 3 December 2026.

```sh
python generate.py ReBot_Arm_RS.urdf
python -m mujoco.viewer --mjcf=wano_bot.xml
```
