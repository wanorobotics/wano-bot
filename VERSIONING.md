# Versioning

One robot, one repository. A version is a consistent set: CAD, bill of materials, URDF, firmware and guide that work together.

| Number | Changes when | Example |
| --- | --- | --- |
| MAJOR | Parts of an existing robot no longer fit | New base, new column |
| MINOR | Something is added and existing robots can be upgraded | New tray frame, new sensor mount |
| PATCH | A fix that does not change how parts fit | Corrected drawing, print setting |

- Before the first physical build the version stays in `0.x`. `1.0.0` is the first robot built and tested from this repository.
- File names carry no version: `hardware/cad/shoulder.step`, never `shoulder-v3-final.step`. Git keeps the history.
- Each release is a Git tag (`v0.1.0`) with the native Fusion archive attached, and an entry in `CHANGELOG.md`.
- Work happens on a branch per change. `main` is always the current consistent version.
- A variant kept alive next to the main design (another column, another tray) is a folder under `hardware/cad/variants/`, not a copy of the whole robot.
