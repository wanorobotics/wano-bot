# Media kit

Everything to talk about Wano Bot, and how the pictures were made.

| Folder | Content |
| --- | --- |
| [`renders`](renders) | The robot on a transparent background |
| [`backgrounds`](backgrounds) | Empty backgrounds: banner 1600 × 760, social 1200 × 630, square 1600, story 1080 × 1920, slide 1920 × 1080 |
| [`models`](models) | `wano-bot.glb`, the 3D model used for the renders (Draco compressed) |
| [`scripts`](scripts) | The scripts that make all of it |

## Make a picture in one minute

1. Take a background and a transparent render.
2. Put the robot over the ring, text on the empty side.
3. Or let the script do it: `node backgrounds.mjs out ../renders/front.png`.

## Colours and fonts

| Use | Value |
| --- | --- |
| Lime | `#b9d51e` |
| Text on lime | `#14180e` |
| Page | `#111510` |
| Gradient, inside to outside | `#3a4629`, `#202a1b`, `#141a12`, `#111510` |
| Text | `#f4f4ed`, muted `#b8bdb2` |
| Label background | `#29321b` |
| Fonts | [Urbanist](https://fonts.google.com/specimen/Urbanist), [Geist Mono](https://fonts.google.com/specimen/Geist+Mono) for labels |

Titles are light (weight 400) and tight (letter spacing -0.05em). One ring, one slanted bar, one corner of dots: no more.

## How the pictures were made

1. **Robot**: Blender 4.5 and Cycles, 96 samples with denoising, transparent film, AgX with medium high contrast. Four area lights: warm key, cool fill, slightly lime rim, low front. Long lenses (62 to 80 mm) keep the proportions. See [`render_robot.py`](scripts/render_robot.py).
2. **Parts**: Blender Workbench, one picture per STL, seen from the side that shows the inner faces. See [`render_parts.py`](scripts/render_parts.py).
3. **Exploded view**: the same parts, each moved away from the centre of its group.
4. **Layout**: an HTML page with the background, the render and the text, captured by a browser. See [`backgrounds.mjs`](scripts/backgrounds.mjs).

```sh
cd media/kit/scripts
blender -b -P render_robot.py -- ../models/wano-bot.glb ../renders
blender -b -P render_parts.py -- ../../../hardware/print/stl /tmp/wano-parts
npm install playwright@1.62.1 && npx playwright install chromium
node backgrounds.mjs ../backgrounds
```

To change the view, edit the list at the end of `render_robot.py`: camera position, target, lens, size. Metres, with x forward, y to the left and z up.

## What you may use

Renders, backgrounds and scripts follow the [licence](../../LICENSE) of this repository. The names and logos of Wano are not licensed. Credit: "Wano Bot, Wano Robotics; arms by Seeed Studio".

The model shows the design before the parts were split for printing. The column is drawn as plain boxes and the tray is left out: their shapes belong to others. Sources: [THIRD-PARTY.md](../../THIRD-PARTY.md).
