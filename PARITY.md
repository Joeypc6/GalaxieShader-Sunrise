# Parity with the original shader

**11%** (12 of 108 rows are Same). Audited 2026-12-05.

- Original: [Hipped's Galaxie Shader](https://github.com/HippedPainter68/hippeds-galaxie-shader) 1.1.0 (`69ff74e`), the WGSL pack.
- Port: v1.0.1 (`0730098`), tested on Sunrise `dev-2026-11-26-ba1f24e`.
- **Same** needs both: the code matches, and a screenshot or test of the port shows it. The original was not run side by side. **Untested** often means the code matches but nobody has looked.
- Count: Same 12, Differs 32, Missing 5, Engine-blocked 0, Untested 59. No row is tied to an open Sunrise issue.

## Sky

| Effect or setting | Status | Note |
|---|---|---|
| Day sky and sun disc | Same | Seen in day and sunset screenshots. |
| Rain greying of the sky | Untested | Code matches; not seen in a test. |
| Sky below the horizon | Differs | Blends into the far-land haze; the original showed nebula or a bright horizon there. |
| Gas giant, its glow and turning moons | Untested | Code and textures match; not seen in a test. |
| Nebula panorama, drift and billow | Same | Seen in night screenshots. |
| Stars | Same | Seen in night screenshots (twinkle needs motion, not captured). |
| Moon with phases and glow | Untested | Code matches; not seen in a test. |
| Comet shape and tails | Same | Seen in a night screenshot. |
| How long a comet stays | Differs | Re-rolled every world day, so it lasts one night; the original kept it several nights. |
| Aurora | Untested | Code matches; not seen in a test. |
| Shooting stars | Untested | Code matches; not seen in a test. |
| Solar eclipse | Differs | Same look, rolled per world day instead of by the original event seed. |
| Lunar eclipse | Differs | Same look, different roll. |
| Rainbow and double bow | Differs | Same drawing; the second-bow roll is per day. |
| Fog bow | Differs | Same drawing; rolled per day. |

## Clouds and light shafts

| Effect or setting | Status | Note |
|---|---|---|
| Cloud shapes and lighting | Same | Seen in day and sunset screenshots. |
| Cloud cover at default settings | Differs | Clearly fewer clouds: default 0.30, original 0.50. |
| Daily change in cloudiness | Differs | Fixed cycle, so each session starts on the clear side. |
| Clouds gathering for rain | Differs | Gather gradually; they jumped with the weather in the original. |
| Cloud drift | Differs | About 0.7 blocks/s the other way; original 3 blocks/s. |
| Cloud shadows on the ground | Untested | Code matches; not seen in a test. |
| Sun and underwater light shafts | Differs | Adds jitter and temporal blending: smoother, may trail slightly. |
| Shafts between clouds | Differs | Beams no longer sweep across the land with the wind. |

## Weather

| Effect or setting | Status | Note |
|---|---|---|
| Rain streaks | Differs | Rain or snow style is chosen by the camera's biome, so it can be wrong at biome borders. |
| Snowfall | Untested | Code matches; not seen in a test. |
| Sheet lightning | Untested | Code matches; not seen in a test. |
| Storm sky darkening | Untested | Code matches; not seen in a test. |
| Rain darkening the ground | Same | Seen in a rain test. |
| Puddles, glints and reflections | Untested | Code matches; not seen in a test. |
| Puddles drying over time | Untested | Code matches; not seen in a test. |
| Rain rings on puddles | Untested | Code matches; not seen in a test. |

## Water

| Effect or setting | Status | Note |
|---|---|---|
| Wave shape | Differs | Short waves are filtered out of the geometry: smoother movement. |
| Wave normals and ripples | Differs | Distant water is calmer and glassier. |
| Rain rings on water | Differs | Fade with distance differently. |
| Refraction and depth colour | Same | Seen in lake screenshots. |
| Foam and falling water | Untested | Code matches; not seen in a test. |
| Seen from below | Untested | Code matches; not seen in a test. |
| Mirror reflections | Differs | Screen-space trace: off-screen or hidden things are missing from the reflection. |
| Sky in the mirror | Differs | No stars, planet, moon, aurora or comet in reflections where the trace misses. |
| Sun and moon glints | Differs | Broader, steadier glint path far away. |
| Caustics | Same | Seen in a shallow-water screenshot. |

## Shadows and lighting

| Effect or setting | Status | Note |
|---|---|---|
| Sun and moon shadows | Same | Seen in day screenshots. |
| Stained-glass tinted shadows | Untested | Code matches; not seen in a test. |
| Torch light filling shadows | Differs | Uses block light only; held or dropped lights may not fill shadows. |
| Base shading and night moon tint | Same | Seen in day and night screenshots. |
| Light through leaves and plants | Untested | Code matches; not seen in a test. |
| Colour of block light on its surroundings | Differs | Only a light source's own faces take its colour; light on other blocks is one colour. |
| Light source colour list | Differs | Candle cakes are not in the warm list; sculk blocks are added. |
| Held and dropped coloured lights | Missing | No held-light colour. |

## Materials and movement

| Effect or setting | Status | Note |
|---|---|---|
| LabPBR normals, smoothness, metal, emission | Untested | Code matches; not seen in a test. |
| Relief: farmland furrows | Missing | Flat. |
| Relief: grass top | Missing | Flat. |
| Relief: logs and stems | Missing | Flat. |
| Relief: plank joints | Missing | Flat. |
| Snow glitter | Untested | Block list matches; not seen in a test. |
| Smooth ice | Untested | Code matches; not seen in a test. |
| Shiny metal blocks | Differs | Waxed copper and the iron and gold pressure plates are not shiny. |
| Polished and glossy blocks | Differs | Polished blackstone bricks lose gloss; smooth sandstones gain it. |
| Ore glow | Untested | Code matches; not seen in a test. |
| Lava surface | Differs | Dimmer, less white-hot. |
| Nether portal | Untested | Code matches; not seen in a test. |
| Leaves swaying | Untested | Code matches; not seen in a test. |
| Grass, flowers and crops swaying | Differs | Potted flowers and saplings no longer sway. |
| Water plants swaying | Untested | Code matches; not seen in a test. |
| Plant shadows moving with them | Untested | Code matches; not seen in a test. |

## Nether, End and underwater

| Effect or setting | Status | Note |
|---|---|---|
| Nether lighting and lava underlight | Untested | Code matches; not seen in a test. |
| Nether haze, heat shimmer and embers | Untested | Code matches; not seen in a test. |
| End violet light | Untested | Code matches; not seen in a test. |
| End black hole, nebula, stars and haze | Untested | Code matches; not seen in a test. |
| Vanilla End sky flashes | Differs | Likely lost: the port discards the vanilla sky. |
| Underwater fog, colour loss and specks | Untested | Not seen in a test. The change at the surface is now on/off. |
| Vanilla fog (lava, powder snow, blindness, darkness) | Untested | The port applies none; not tested, and unknown whether the original got it from its engine. |

## Post effects

| Effect or setting | Status | Note |
|---|---|---|
| Biome haze | Untested | Code matches; not seen in a test. |
| Bloom | Differs | Rounder, and very strong glow is capped. |
| Golden hour and filmic colour | Same | Seen in the sunset screenshot. |
| Auto exposure | Untested | Code matches; not seen in a test. |
| Vignette | Same | Seen in screenshots. |
| Smooth edges (FXAA) | Untested | Code matches; not seen in a test. |
| Depth of field | Untested | Code matches; not seen in a test. |
| Motion blur | Untested | Code matches; not seen in a test. |
| Chromatic aberration | Untested | Code matches; not seen in a test. |
| Glass, rain and particle blending | Differs | Blended in gamma space, so tones differ slightly. |

## Settings

| Effect or setting | Status | Note |
|---|---|---|
| Option: Shadows | Untested | Code, default and range match; changing it was never tested. |
| Option: Water mirror | Differs | Switches the screen-space mirror. |
| Option: Coloured light | Differs | Same range; the effect differs as above. |
| Option: Light shafts | Untested | Code, default and range match; changing it was never tested. |
| Option: Bloom | Untested | Code, default and range match; changing it was never tested. |
| Option: Haze | Untested | Code, default and range match; changing it was never tested. |
| Option: Clouds | Differs | Default 0.30, original 0.50. |
| Option: Cloud quality | Untested | Code, default and range match; changing it was never tested. |
| Option: Wet ground | Untested | Code, default and range match; changing it was never tested. |
| Option: Puddle drying time | Untested | Code, default and range match; changing it was never tested. |
| Option: Lightning flashes | Untested | Code, default and range match; changing it was never tested. |
| Option: Wind | Untested | Code, default and range match; changing it was never tested. |
| Option: Wave height | Untested | Code, default and range match; changing it was never tested. |
| Option: Wave speed | Untested | Code, default and range match; changing it was never tested. |
| Option: Nebula brightness | Untested | Code, default and range match; changing it was never tested. |
| Option: Star density | Untested | Code, default and range match; changing it was never tested. |
| Option: Aurora | Untested | Code, default and range match; changing it was never tested. |
| Option: Day blue | Untested | Code, default and range match; changing it was never tested. |
| Option: Exposure | Untested | Code, default and range match; changing it was never tested. |
| Option: Auto exposure | Untested | Code, default and range match; changing it was never tested. |
| Option: Saturation | Untested | Code, default and range match; changing it was never tested. |
| Option: Smooth edges | Untested | Code, default and range match; changing it was never tested. |
| Option: Depth of field | Untested | Code, default and range match; changing it was never tested. |
| Option: Motion blur | Untested | Code, default and range match; changing it was never tested. |
| Option: Chromatic aberration | Untested | Code, default and range match; changing it was never tested. |
| Option: Vignette | Untested | Code, default and range match; changing it was never tested. |

## Added by the port (not counted)

- An orange glow around lava seen from far away.
- Settings for volumetric clouds on or off and for the block light colour.
