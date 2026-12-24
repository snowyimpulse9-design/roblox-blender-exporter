# Roblox Blender Batch Exporter

Early-stage Blender 4.x add-on for exporting selected meshes as individual FBX files with sanitized names and a JSON manifest. Existing files are not overwritten. Empty meshes are skipped. Face counts refer to source meshes, not evaluated geometry.

## Usage
1. Open exporter.py in Blender's Text Editor and run the script once.
2. In Object Mode, select meshes.
3. Choose File > Export > Roblox Batch FBX and select a destination filename (its parent folder is used).
4. Review the manifest and import the FBX files into Roblox Studio using its importer.

## Status
Python syntax checked only; Blender execution and Roblox import compatibility have not been tested. No affiliation with Roblox or Blender. OBJ export, texture validation and evaluated triangle counts are planned, not implemented.
