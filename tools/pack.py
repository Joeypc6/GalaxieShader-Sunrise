#!/usr/bin/env python3
"""Build GalaxieShader.zip (shaders/, LICENSE.txt, README.md) with forward-slash entry names."""
import pathlib
import zipfile

root = pathlib.Path(__file__).resolve().parent.parent
files = [root / "LICENSE.txt", root / "README.md"]
files += sorted(p for p in (root / "shaders").rglob("*") if p.is_file())
with zipfile.ZipFile(root / "GalaxieShader.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for path in files:
        z.write(path, path.relative_to(root).as_posix())
print(f"GalaxieShader.zip: {len(files)} files")
