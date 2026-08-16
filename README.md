# BB Align People

Point a crowd at something. Select your characters, make the thing they should
be looking at the active object, press **Orient**, and every selected object
turns to face it.

Each object is rotated so its local **-Y** axis points at the active object,
with local Z kept as up. That is the axis a character imported from Mixamo
faces along, so a row of scattered people ends up facing the camera, a prop or
whatever else is active. Only rotation changes — location and scale are left
alone.

## Install

Blender 4.5 or newer.

1. Download `BB_Align_People.zip` from
   [Releases](https://github.com/riouxr/BB_Align_People/releases).
2. **Edit > Preferences > Add-ons > Install from Disk**, pick the zip.

## Use

1. Select the objects to orient, then shift select the target so it becomes the
   active object.
2. **View3D > N-panel > Animation > BB Align People**.
3. Press **Orient**.

The rotation mode of each oriented object is switched to quaternion. Objects
sitting exactly on top of the target are skipped, since there is no direction
to face.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
