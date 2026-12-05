# Hipped´s Galaxie Shader (shaders/ format)

<img src="https://raw.githubusercontent.com/Joeypc6/GalaxieShader-Sunrise/main/icon.png" alt="Galaxie shader icon" width="128">

A shader pack for [Sunrise](https://github.com/sunrise-org/sunrise) in the `shaders/` (Iris/OptiFine) format: a
night sky with a nebula, stars, planets, auroras and rare sky events, volumetric clouds, light shafts, a mirrored
water surface, rain puddles, shadows and coloured block light.

By Joeypc6, based on Hipped's Galaxie Shader by HippedPainter68 (https://github.com/HippedPainter68/hippeds-galaxie-shader).

## Screenshots

![The nebula and stars over a savanna at night.](https://raw.githubusercontent.com/Joeypc6/GalaxieShader-Sunrise/main/page/night-galaxy.png)
*The nebula and stars over a savanna at night.*

![Sunset over a lake, with the pack's clouds.](https://raw.githubusercontent.com/Joeypc6/GalaxieShader-Sunrise/main/page/sunset.png)
*Sunset over a lake, with the pack's clouds.*

![Mirrored water and a shipwreck at a lake shore in the morning.](https://raw.githubusercontent.com/Joeypc6/GalaxieShader-Sunrise/main/page/shore.png)
*Mirrored water and a shipwreck at a lake shore in the morning.*

![Lava lighting the ground under the night sky.](https://raw.githubusercontent.com/Joeypc6/GalaxieShader-Sunrise/main/page/lava-glow.png)
*Lava lighting the ground under the night sky.*

## Licence

Licensed under the PolyForm Shield License 1.0.0 with the Sunrise Additional Terms 1.0 (LICENSE.txt), as in Sunrise's
LICENSE blob b8ca21bee4b3c2e99e6b3b3bcb94a7389ca50d15, or any later version published under its section 5.

## Install

1. Download `GalaxieShader.zip` from the releases page and drop it, unzipped or not, into `shaderpacks/` beside
   `options.txt` (Open Pack Folder on the Shader Packs page opens it).
2. Pick it on Options > Sunrise Settings > Extras > Sunrise Graphics > Shaders > Shader Packs.... Shader Options...
   on the same page changes its settings.

For development, `SUNRISE_SHADER_PACK=GalaxieShader` (the pack's folder or file name in `shaderpacks/`) runs the
pack whatever the page says.

Needs a loader with `customTexture` (Sunrise, Iris); OptiFine does not read the pack's textures.

## About this version

Ported to the shaders/ format by Joeypc6, from the tuned Sunrise WGSL version of the pack (shader API 0.2). The
look, the effects and the options follow the WGSL pack's (see Known issues for where they differ); the code is Galaxie's own, rewritten in GLSL for the
format's programs (gbuffers, shadow, deferred, composite, final). Changed for the format:

- Coloured block light: a light source's own faces take its colour; light that reaches other blocks takes one
  warm colour (option "Block light colour", Torch by default), since the format gives no per-point light colour.
- Water's mirror is traced on screen (as the puddles' is), with the pack's sky where the trace finds nothing.
- Rare sky events (eclipses, comets, second rainbows) are rolled per world day.
- Snow or rain streaks are told apart by the biome at the camera.
- LabPBR relief as geometry (Sunrise's displacement) and Sunrise's dynamic-light colour are not in the format.

## Compatibility

Compile-checked on Sunrise Dev 814d486 (every program of the pack builds). Last tested in game on
`dev-2026-11-26-ba1f24e`.

## Known issues

[PARITY.md](https://github.com/Joeypc6/GalaxieShader-Sunrise/blob/main/PARITY.md) compares the pack with the original effect by effect. The main differences:

- Light that falls on other blocks has one colour; held and dropped items give no coloured light.
- No surface relief on farmland, grass tops, logs or planks.
- Water reflections only show what is on screen, without stars, moon, aurora or comets.
- Fewer clouds by default than the original, drifting differently.
- Not tested: the pack applies no vanilla fog, so lava, powder snow, blindness and darkness may not limit your view.
- Not yet in the Sunrise registry ([sunrise-mods#207](https://github.com/sunrise-org/sunrise-mods/issues/207)).

The full list is on the [project page](https://joeypc6.github.io/GalaxieShader-Sunrise/#known-issues).
