# Making a theme

A theme is an add-on: one folder, one theme. Delete the folder and the theme and its settings are gone.

```
<data folder>/addons/themes/<theme id>/
  theme.json      the theme (required)
  settings.json   values changed on this computer (optional, written by the program)
  LICENSE         the theme's own licence (optional)
```

- The default data folder is `~/.local/share/whaybench`.
- `<theme id>` is the folder name: lowercase letters, digits and `-`. `default` is the name of the theme in the program and cannot be used.
- A folder appears under `Settings → Theme`. Changes to the file show within 2 seconds.
- Before a theme is chosen, and when the theme in use is deleted, Light is in force; without it, the default the
  program holds. The default is not in the list while any theme folder is there.
- The menu orders themes by a grade Whaybench gives a theme when it first sees it (Light 3, Dark 4, Flat 5, any other
  7; 0 for a theme an update of Whaybench brings with it) and the person can change in the theme settings, then by
  name. A theme does not set its own place.
- `name` is in English; `names` gives it in other languages (`{ "ko": "..." }`). A language add-on can also translate it with the key `theme-<theme id>`, which comes first.

The quickest way is to copy `flat/theme.json` and change it. With Claude Code, the `whaybench-theme` skill of the
context-map plugin knows this format and the themes that come with Whaybench: ask Claude to make a theme.

`whaybench theme check <folder>` checks a theme before it is used: text that does not read against its panel or
title bar, files it names that are not there, and settings that cannot show fail.

## File format

```json
{
  "format": 1,
  "name": "Black",
  "version": "1.0",
  "palette": { "night": "#1a1b26" },
  "base":  { "background": "night" },
  "frame": { "gap": 12, "surface_top": "night" }
}
```

A missing key takes the default in the tables below. Unknown keys are ignored. A bad value takes the default for that key only. A file that is not valid JSON is not listed.

## Top level

| Key | Value | Meaning |
|---|---|---|
| `format` | number, now 1 | Version of this file format |
| `name` | text | Name in the menu, in English; without one, the folder name |
| `names` | language: text | The name in other languages, by language code |
| `version` | text | Version of the theme |
| `license` | text | The theme's licence as an SPDX identifier (`Apache-2.0`, `CC-BY-4.0`), or `LicenseRef-<name>` with its terms in the folder's `LICENSE`. Optional, for people who copy or pass the theme on; the program does not show it. A theme carries its own licence, apart from Whaybench's |
| `palette` | name: colour | Colours to call by name below |
| `base` | see below | The four base colours |
| `frame` | see below | Colours and sizes of the frame |

A **colour** is a `palette` name, `#rrggbb`, or `#rrggbbaa` with transparency.

## `base`: base colours

Panel apps take their text and background from these.

| Key | Meaning | Default |
|---|---|---|
| `background` | Background | `#eff1f5` |
| `surface` | Quieter surfaces | `#e6e9ef` |
| `text` | Text | `#4c4f69` |
| `accent` | Emphasis, links, chosen rows | `#1e66f5` |

## `base`: fonts

| Key | Meaning | Default |
|---|---|---|
| `font` | Font of the panels: one family, or several separated by commas, the first that has a character drawing it (`OpenDyslexic, KoddiUD OnGothic`: Latin from the first, Hangul from the second) | `sans-serif` |
| `font_size` | Its size in points, 6 to 24 | `10` |
| `title_size` | Size of the title bar text in pixels, 8 to 32; the bar's height follows it (`title_height`) | `14` |
| `title_height` | Height of the title bar in percent of `title_size`, 140 to 300: lower it and raise `title_size` for larger text in a bar of the same height | `215.4` |
| `title_font` | Font of the title bar and tab text: one family, or several separated by commas as fontconfig takes them | `sans` |
| `title_weight` | Its weight, 100 (thin) to 900 (black), as CSS `font-weight`; a variable font is set to it | `700` |
| `title_spacing` | Pixels added between the letters of the title bar text, 0 to 10: wide spacing reads lighter and more formal | `0` |
| `terminal_font` | Font of the conversation terminals | `monospace` |
| `terminal_size` | Its size in points, 6 to 32 | `12` |

A theme can bring its fonts: `.ttf`, `.otf` or `.ttc` files in a `fonts/` folder of the theme. At its start Whaybench puts
them in the person's font folder (`~/.local/share/fonts/whaybench/<theme id>/`), where the panels, the background
apps and the view panel find them by name, and takes them away with the theme. Put each font's licence beside it; a
font the theme names and does not bring is the system's, or the desktop's sans when it is not there.

The terminals also take the panel colour (`frame.panel`) as their background and `text` as their text.

## `frame`: sizes

In screen pixels, from 0 to 64.

| Key | Meaning | Default |
|---|---|---|
| `outer` | Between the window's edge and a panel | 0 |
| `gap` | Between two panels side by side | 0 |
| `pad` | Around the app inside a panel (left, right, below) | 0 |
| `radius` | Corner radius of panels | 0 |
| `border_width` | Panel border width | 0 |
| `shadow_size` | Panel shadow size | 0 |
| `joint_width` | Width of joint lines | 2 |
| `dock_dot_size` | Diameter of the dot in the middle of a title bar that docks a panel | 10 |
| `dock_ring_size` | Diameter of the five targets on each panel while one is docked | 48 |

## `frame`: light and shadow

In percent, from 0 to 100. At 0 (the default, but for `back_lift`) a theme stays flat.

| Key | Meaning | Default |
|---|---|---|
| `shadow_drop` | How far a panel's shadow falls below it, as a share of `shadow_size`; 0 keeps an even shadow all round | 0 |
| `back_lift` | How high the panels behind stand against the front one: their shadow falls this share as far | 55 |
| `border_light` | How much lighter a panel's border gets at the top | 0 |
| `border_shade` | How much darker a panel's border gets at the bottom | 0 |
| `bar_gloss` | How much lighter the upper half of a title bar is | 0 |
| `bar_shine` | A bright line along the top of a title bar, inside the border | 0 |
| `bar_shade` | A shade at the foot of a title bar, parting it from the panel | 0 |
| `surface_light` | A light above the window's top middle, on the surface behind the panels | 0 |
| `surface_vignette` | The surface darker towards the window's edges | 0 |
| `panel_light` | The same light on the panels' frames | 0 |
| `panel_shade` | The same darkening on the panels' frames towards the edges | 0 |

## `frame`: opacity

In percent, from 0 to 100; 100 (the default) is opaque.

| Key | Meaning | Default |
|---|---|---|
| `window_opacity` | The surface behind the panels; below 100 the desktop shows through, where the desktop allows it | 100 |
| `panel_opacity` | Every panel's frame, title bar and fill; its text and app content stay solid (an app that paints its own background, such as a web page, stays opaque) | 100 |
| `back_opacity` | The panels other than the front one, on top of `panel_opacity` | 100 |

`glass_blur`, in pixels from 0 to 64 (default 0, no glass): a floating panel or dialog shows what lies under it blurred this far, where the panel is see-through.

`panel_blur`, the same for every other panel (default 0): the surface, its backdrop and the panels behind show through blurred, a turned panel's (`frame.tilt`) in its turned shape. Each panel then draws what lies under it again whenever that changes; with a moving `frame.backdrop_shader` that is every frame, which a slow graphics card feels: offer it in `settings` so it can be set to 0.

`dock_refraction`, in percent (default 0): the five docking targets enlarge what lies under them towards their middle, like a drop of water.

## `frame`: when joint lines show

| Key | Value | Meaning | Default |
|---|---|---|---|
| `joint_show` | `always` | Always | `always` |
| | `active` | While dragging a panel or border, or with the pointer on a border | |
| | `never` | Never | |

## `frame`: colours

| Key | Meaning | Default |
|---|---|---|
| `surface_top` | Surface behind the panels, top | `base.background` |
| `surface_bottom` | Surface behind the panels, bottom (a gradient if different) | `surface_top` |
| `panel` | Inside of a panel | `base.background` |
| `bar_top` | Title bar, top | `base.surface` |
| `bar_bottom` | Title bar, bottom | `bar_top` |
| `front_top` | Title bar of the panel in front, top | `bar_top` |
| `front_bottom` | Title bar of the panel in front, bottom | `front_top` |
| `border` | Panel border | `base.surface` |
| `front_border` | Border of the panel in front | `base.accent` |
| `tab_front` | The tab in front | `base.background` |
| `front_bar_text` | Text on the title bar of the panel in front, and the chosen tab's | `base.text` |
| `bar_text` | Text on the other title bars and tabs | `base.text` softened toward the bar, still 4.5:1 |
| `shadow` | Panel shadow | `#00000040` |
| `shared` | Line where panels join | `#fe640b` |
| `wall` | Line along the window's edge | `#04a5e5` |
| `edge` | The border about to be dragged | `#d20f39` |
| `dock_dot` | The docking dot | `#e64553` |
| `dock_ring` | The docking targets: soft circles, see-through toward their edge | `base.accent` at half |

## `frame.ornament`: pictures along the border and the title bar

An ornament is a picture in the theme's folder laid along a panel the way CSS `border-image` lays one along a box:
the picture is cut into nine by `slice`, the four corners stay as they are, the four edges fill the sides, and the
middle is drawn only with `fill`. It can reach past the panel (`outset`): it is only drawn there, and a press goes to
what lies under it.

```json
"frame": {
  "ornament": {
    "border": { "image": "meander.svg", "slice": 24, "width": 18, "outset": 6, "repeat": "round" },
    "bar":    { "image": "frieze.svg", "slice": [0, 32], "repeat": ["repeat", "stretch"], "fill": true }
  }
}
```

| Key | Value | Meaning | Default |
|---|---|---|---|
| `border` | ornament | Laid along the panel's whole edge | none |
| `bar` | ornament | Laid along the title bar | none |
| `front_border` | ornament | `border` of the panel in front | `border` |
| `front_bar` | ornament | `bar` of the panel in front | `bar` |

An ornament:

| Key | Value | Meaning | Default |
|---|---|---|---|
| `image` | file name | An `.svg`, `.png` or `.webp` in the theme's folder; a name with `/` or starting with `.` is not read | required |
| `slice` | 1 to 4 numbers, 0 to 2048 | Where the picture is cut, from its top, right, bottom and left edge, in its own pixels (an SVG: its units) | required |
| `width` | 1 to 4 numbers, 0 to 256 | How wide each side is drawn, in screen pixels | `slice` |
| `outset` | 1 to 4 numbers, 0 to 128 | How far it reaches past the panel on each side | 0 |
| `repeat` | one of `stretch`, `repeat`, `round`, or two: across, then down | How an edge fills its side: drawn out, tiled from the middle, or tiled with whole tiles only | `stretch` |
| `fill` | true or false | Draw the middle piece too | false |
| `height` | file name | A picture laid out like `image` whose light parts stand out, for `frame.light`; without one, the ornament's own light parts stand out and its dark lines sink | none |

One to four numbers are read as in CSS: one for all sides; two for top and bottom, then left and right; three for
top, left and right, bottom; four for top, right, bottom, left. When the widths of two sides together are larger than
the panel, all are made smaller by the same share. The border is drawn over the bar, and the bar's text over both.
An SVG has no text of its own: write letters as paths.

## `frame.light`: light over the ornaments

A point light above the window, as 2D engines light sprites that have a normal map (Godot's Light2D, Unity's 2D
lights). The ornaments get relief from their height: slopes facing the light turn lighter, slopes turned away darker,
and where a slope faces between the light and the eye it glints. A flat part keeps its colour. Since each panel lies
somewhere else under the light, each catches it differently, and a panel moved catches it anew.

```json
"frame": { "light": { "x": 0.5, "y": -0.2, "height": 600, "colour": "#fff4d8", "shade": 50, "glint": 60, "sharpness": 24, "relief": 6 } }
```

| Key | Value | Meaning | Default |
|---|---|---|---|
| `x`, `y` | -1 to 2 | Where the light is, as a share of the window's width and height; below 0 is above the top | 0.5, -0.2 |
| `height` | 1 to 5000 | How high above the screen, in pixels: lower lights rake across the relief | 600 |
| `colour` | colour | The light's colour, seen in the glints | `#fff8e0` |
| `shade` | 0 to 100 | How much slopes turn lighter or darker | 50 |
| `glint` | 0 to 100 | How strong the glints are | 60 |
| `sharpness` | 1 to 200 | How narrow the glints are | 24 |
| `relief` | 0 to 64 | How steep the height is | 6 |
| `sweep` | 0 to 1 | How far the light sweeps to each side and back, as a share of the window's width, like a follow spot; 0 keeps it still. The ornaments are then drawn again 30 times a second; `frame.post.motion` 0 stills it too. Only with a graphics card | 0 |
| `period` | 4 to 3600 | Seconds the sweep takes there and back; one that divides 3600 never jumps | 60 |

Without `frame.light` the ornaments are drawn as they are. With a graphics card the light is worked out there, and a
panel moved only gives the light new numbers; without one it is worked out on the processor, and a panel is lit again
only when it moves or changes size.

## `frame.overlay`: a picture over the panels

A picture in the theme's folder tiled over each panel from its corner, over its app and text too: a paper, a cloth,
a stone. Draw it so its edges meet when tiled (no seam), and keep it faint: it lowers the contrast of text.

```json
"frame": { "overlay": { "image": "paper.png", "opacity": 15, "layout": "scatter" } }
```

| Key | Value | Meaning | Default |
|---|---|---|---|
| `image` | file name | An `.svg`, `.png` or `.webp` in the theme's folder | required |
| `opacity` | 0 to 100 | How strong it is drawn; 0 draws nothing | 100 |
| `scale` | 0.25 to 4 | Times its own size | 1 |
| `layout` | `tile`, `scatter` | `tile` repeats it from the panel's corner. `scatter` lays it in hexagons, each turned and moved at random, blended where they meet, so no repeat shows (hex-tiling); it is laid once over the whole screen, anew with each theme or screen size, and each panel shows the part under it | `tile` |
| `turn` | 0 to 180 | With `scatter`: the hexagons turn in steps of this many degrees; 0 turns them to any angle | 0 |

## `frame.backdrop`: a picture on the surface

A picture in the theme's folder on the surface behind the panels, over its colours and under the panels' shadows: a
wallpaper. It takes the same keys as `frame.overlay` (`image`, `opacity`, `scale`, `layout`, `turn`); it is laid from
the window's top left corner. Where the panels stand close it barely shows: give the theme a wider `gap`.

## `frame.post`: a pass over the panels' content

The panels' content (their apps, text and all) drawn through a shader on the graphics card. A still panel is not drawn
again; a panel whose content changes is drawn through the pass again.

```json
"frame": { "post": { "shader": "crt", "parameters": { "curve": 0.12, "spread": 1 } } }
```

| Key | Value | Meaning | Default |
|---|---|---|---|
| `shader` | `crt` or a `.frag` file | A shader of the program's, `crt`: a cathode ray tube after the one-pass CRT shaders (crt-geom, crt-lottes): a curved screen with black past its edge and a soft vignette, and red and blue landing apart from green. Or a fragment shader in the theme's folder (see below) | required |
| `blur` | 0 to 64 | For a file: the shader is also given the content blurred this many pixels far, for glows and halation | 0 |
| `picture` | as `frame.overlay` | For a file: a picture of the theme's tiled over the content (`image`, `scale`), for the shader to mix as it likes: multiply, screen, a mask | none |
| `motion` | 0 or 1 | For a file that reads `time`, `since` or `pointer`, and for a sweeping `frame.light`: 0 stops it where it is, and its panels are no longer drawn again 30 times a second; offer it in `settings` so a person can still the theme | 1 |
| `parameters` | name: number | For `crt`: `curve` (0 to 1, default 0.1), how much the picture bulges, and `spread` (0 to 8, default 1), how many pixels red and blue land apart from green. For a file: up to 16 numbers of its own, each a `uniform float` of that name | |

The parameters can be offered in `settings` (`frame.post.parameters.curve`). Without a graphics card's shaders the
content is drawn as it is.

### A shader of the theme's own

A `.frag` file in the theme's folder, in GLSL ES 1.00, that writes `void main()` and sets `gl_FragColor`. The program
puts these before it:

```glsl
uniform float alpha;       // the panel's opacity: fade what the shader adds by it (a border), not the content, so text stays solid
uniform vec2 px;           // the content's size in pixels
uniform float time;        // seconds, in steps of 1/30, back to 0 after an hour
uniform float front;       // 1 on the panel in front, 0 on the others
uniform float role;        // what the panel shows: 1 conversation, 2 answer, 3 input, 4 view, 5 map, 6 sessions and files, 0 other
uniform float agent;       // the chosen conversation's agent: 1 working, 2 waiting on the person, 0 neither (done, idle)
uniform float since;       // seconds since agent last changed, up to 3600; another conversation chosen, or motion 0, gives 3600
uniform vec2 pointer;      // the mouse pointer over the content, 0 to 1 across it; outside 0 to 1 it is off the panel; (-1, -1) with motion 0;
                           // where it last was in the window when it has left the window
uniform vec4 area;         // the content's place in the window, in pixels: x, y, width, height
uniform vec2 screen;       // the window's size in pixels
vec2 on_screen();          // where this pixel is across the whole window, 0 to 1: one light can run on from panel to panel;
                           // on a panel turned by frame.tilt, where it lies flat, so a light meets its edge a little apart
uniform float glow;        // one line like this for each parameter
vec2 place();              // where this pixel is in the content, 0 to 1
vec4 content(vec2 p);      // the content at p (0 to 1), premultiplied; read past the edge, the edge
vec4 blurred(vec2 p);      // the content blurred `blur` pixels far at p; without `blur`, the content
vec4 picture(vec2 p);      // the `picture` tiled over the content at p; without one, transparent
```

With `front` and `role` a theme can treat panels apart: light the answer and the view and let the others fall
into shade, or blur the panels behind with `blurred`. A panel is drawn again when either changes. With `agent` and
`since` the theme can follow the work: tense while the agent works, a flare in the seconds after a turn ends
(`agent` 0 and `since` small). With `pointer` a light or a lens can follow the mouse.
Like `time`, reading `since` or `pointer` makes the shader move.

A multiply is `col * picture(p).rgb`, a screen `1.0 - (1.0 - col) * (1.0 - picture(p).rgb)`.

A shader that reads `time` moves by itself: its panels are drawn through it again 30 times a second (their content is
not laid out again for that). One that does not read it is drawn only when the content changes.

The content is laid out once per change and the blur made from a copy a quarter of its size, so a wide blur costs
no more than a narrow one.

```json
"frame": { "post": { "shader": "tube.frag", "blur": 24, "picture": { "image": "mask.png" }, "parameters": { "glow": 0.6 } } }
```

A shader runs for every pixel of every panel on the graphics card, and a theme can come from someone else, so the
file is held to a shape whose work has a known end: the GLSL ES 1.00 rules for loops (Appendix A), which not every
driver enforces, and a little more. A file that breaks a rule, or does not compile, is not used, the content is drawn
as it is, and `whaybench theme check` says why:

- no more than 16 KiB, ASCII only;
- no `while` or `do` loops; a `for` loop has one shape, `for (int i = 0; i < 64; i++) { ... }` (`<=` and `++i` too),
  counts to a number written in it, no more than 64, and does not write its counter in its body;
- `for` loops stand in `main`, not in one another, at most eight;
- no `out` or `inout` parameters, and no line for the preprocessor (`#define`, `#version`, `#pragma` ...): a macro
  could hide loops inside loops, or name again what the program puts before the text;
- a parameter's name is lowercase letters, digits and `_`, not a GLSL keyword or built-in function, not one of the
  names the program puts before that kind of shader (`content`, `picture`, `px`, `time` ... for this one; `lit`,
  `part`, `colour`, `normal`, `atlas` ... for `frame.ornament_shader`; `size`, `pointer`, `panels` ... for
  `frame.backdrop_shader`; `area`, `behind`, `shape` ... for `frame.glass_shader`; `matrix`, `tex_matrix`, `vert`,
  `position` for any, the names of the program's vertex shader) and not starting `gl_`, and its value is a number from
  -10000 to 10000;
- `behind` (in a glass shader) and `panel_distance` (in a backdrop shader) loop themselves: they are called only in
  `main` and not inside one of its `for` loops.

When glslang (`glslangValidator`) is installed, `whaybench theme check` also compiles the shader as the program
does and gives the compiler's errors, with line numbers of the file.

These keep a loop from running on, not a shader from being slow: a theme's shader is still worth trying on the
graphics card it is meant for.

## `frame.ornament_shader`: a shader over the ornaments

A `.frag` file of the theme's, drawn over the ornaments instead of the program's light: lamps that blink, a light
running along a border, a border that changes with the agent. It takes `shader`, `parameters` and `motion` as
`frame.post` does and is held to the same rules, and it is drawn only with `frame.light` and a graphics card (give the
light `shade` and `glint` 0 to keep the ornaments flat). Before its text the program puts:

```glsl
uniform vec2 px;           // the ornament's size in pixels, past the panel by its outset
uniform float time;        // seconds, as in frame.post
uniform float front;       // 1 on the panel in front
uniform float agent;       // the chosen conversation's agent: 1 working, 2 waiting on the person, 0 neither
uniform float since;       // seconds since agent last changed
uniform float part;        // 0 the border, 1 the title bar
vec2 place();              // where this pixel is across the ornament, 0 to 1
vec4 lit();                // the ornament here as frame.light leaves it, premultiplied; transparent off it
vec4 base();               // the ornament here as drawn, unlit, premultiplied
vec3 normal();             // which way its surface faces here: x right, y down, z toward the eye; (0, 0, 1) where flat
vec4 picture(vec2 uv);     // the shader's `picture` (0 to 1 across it), laid 256 pixels square whatever the
                           // ornament's size; transparent without one
vec4 matcap(vec3 n);       // the picture as a lit sphere (a material capture, as Blender and ZBrush shade with one):
                           // what a surface facing `n` shows; a picture of a polished ball in a studio makes chrome
```

`picture` takes the same keys as `frame.overlay`; only `image` is read. Draw it as a ball seen head on, filling the
square: its middle is a surface facing the eye, its upper left edge one facing up and left.

```json
"frame": { "ornament_shader": { "shader": "metal.frag", "picture": { "image": "platinum.png" }, "parameters": { "polish": 0.85 } } }
```

and `light_at`, `light_h`, `colour`, `shade`, `glint`, `sharpness`, `origin`, the light's own. A shader that does only
`gl_FragColor = lit() * alpha;` draws what the program draws. Reading `time` or `since` makes it move: every ornament is
then drawn again 30 times a second.

```json
"frame": { "ornament_shader": { "shader": "lamps.frag", "parameters": { "blink": 1 } } }
```

## `frame.backdrop_shader`: a shader over the surface

A `.frag` file of the theme's that draws on the surface behind the panels, over `frame.backdrop`'s picture and under
the panels' shadows: stars drifting past, a curtain stirring, rain. It takes `shader`, `parameters` and `motion` as
`frame.post` does and is held to the same rules; only with a graphics card.
Several can lie one over another: a list of up to 8 (`"backdrop_shader": [{ "shader": "sky.frag" }, { "shader":
"stars.frag", "picture": { "image": "stars.png" } }]`), the first lowest, each drawn over the ones before with its own
alpha, after CSS's several backgrounds (there the first is on top). A setting reaches a layer of a list only by its number, as JSON Pointer does
(`frame.backdrop_shader.0.motion`); a choice there gives a whole list (`[{ "shader": "sky.frag" }]`). What a person
saved before a theme turned its one shader into a list is read as the first layer's. Each has its own picture, named pictures,
parameters, `motion` and `area`, and each may read the field and `app(uv)`; the pictures in space
(`frame.backdrop_sprites`) lie over the one at their `layer`, and a layer goes on with their walk only when its shader
reads `walked` or `turn`; with background apps that the first does not
read, the apps take the first's place, whatever the layers over it read (with the first place left empty, they lie
under all the layers); the pictures in space then lie over the apps. A layer whose shader does not compile is left
out, and one whose `motion` is 0 does not follow the walk. A setting reaches a layer by its place: `frame.backdrop_shader.1.parameters.glow`.

Before its text the program puts:

```glsl
uniform vec2 size;         // the window's size in pixels; `px` is the same
uniform float time;        // seconds, as in frame.post
uniform float agent;       // the chosen conversation's agent: 1 working, 2 waiting on the person, 0 neither
uniform float since;       // seconds since agent last changed (3600 with motion 0)
uniform vec2 pointer;      // the mouse pointer over the window, 0 to 1 ((-1, -1) with motion 0)
uniform vec4 panels[16];   // the panels' boxes in window pixels (x, y, width, height), topmost first; a turned
                           // panel as the box it covers
uniform float panel_count; // how many of them there are
uniform float panel_radius;// their corner radius in pixels
uniform vec4 app_frame;    // the background app's window on the surface in pixels (the topmost app that shows
                           // anything): x, y of its corner, width, height; an app laid on the whole window starts
                           // above the surface by the menu bar (the surface itself without an app): where the app
                           // lays a picture is found from it
vec2 place();              // where this pixel is across the window, 0 to 1
float panel_distance(vec2 at); // how far `at` (window pixels) lies from the nearest panel's rounded box; below 0 inside
vec4 picture(vec2 uv);     // the theme's picture (`picture`) at uv, 0 to 1 across it; transparent black without one
vec4 app(vec2 uv);         // what the background app shows at uv, 0 to 1 across the surface; transparent black without one
vec4 picture_NAME(vec2 uv); // each named picture (`pictures`) at uv, 0 to 1 across it; past 0 to 1 again for one that repeats
vec4 picture_NAME(vec2 uv, float blur); // the same, softened: read from its smaller copies, 1 as soft as half its size
uniform float walked;       // where the walk of `frame.backdrop_sprites` is, folded at the table's `period`; 0 without them
uniform float turn;         // how far the table's turn to the next look has gone, 0 to 1; 0 without one
```

With the panels a theme can draw on the surface what they do to the light: a shadow of its own colour, light gathered
at a glass panel's edge (`panel_distance(place() * px - vec2(9.0, 14.0))` is the panels moved down and right, as a
light from the upper left throws them). Loop over `panels` as over anything else, and stop at `panel_count` with
`break`.

An app may stand behind the panels as the surface: one that asks for the background or bottom layer of
wlr-layer-shell (swaybg for a picture, mpvpaper for a film, a page in a layer-shell window). With such an app the
theme's backdrop picture and backdrop shader are not drawn and the app shows in their place, unless the shader reads
it: `vec4 app(vec2 uv)` is what the apps show at `uv`, 0 to 1 across the surface, so a shader can wrap a film round a
globe, bend it or lay rain over it. The shader is drawn again whenever the app shows something new. It is one
texture: a shader that reads `app` reads no `picture` (it gives transparent black), and one that reads the field reads
no app. Without an app, `app` gives transparent black and the theme draws as it always does.

The shader's colour takes the place of the app's: to lay something see-through over the app (rain, a glow), mix the
two in the shader, premultiplied: `gl_FragColor = rain + app(place()) * (1.0 - rain.a);`. The app is laid out on the
whole window, so its top and bottom lie under the menu bar and the status line, as a wallpaper lies under a desktop's
bars. Only the background and bottom layers are taken: a GTK4 app with gtk4-layer-shell asks for the top layer unless
it names one, and is refused.

A theme can bring the app itself: `"backdrop_app": { "command": "python3", "args": ["film.py", "earth.mp4"], "env":
{ "LD_PRELOAD": "libgtk4-layer-shell.so.0" } }` under `frame` runs that program in the theme's folder, confined
(below), pointed at Whaybench's window, while the theme is in force; it is stopped when the theme changes and when
Whaybench ends, and one that ends by itself is not started again until the theme or the program changes. Confined, it
runs at once, however the theme is chosen. One with `"network": true` runs only after the person confirms it, when
choosing the theme from the menu (the theme's other programs run meanwhile, and the status line says the theme does
not work properly until then); confirmed once, the theme is not asked about again, also when it changes. Without
bubblewrap no program runs. A changed program file is read when the program
next starts (the theme chosen after another one, or Whaybench started); a changed command, argument or variable starts
it anew at once. What it starts is stopped with it, and it ends if Whaybench dies. Chosen any other way
(`whaybench ctl theme`), a program asking for the network that is not confirmed does not run.

With `area` (`[x, y, width, height]`, 0 to 1 across the window) only that part moves: the rest is drawn once, with
`time` 0 and no pointer, and only the part is drawn again 30 times a second, so the screen, and the desktop under the
window, take only that part anew, as a game draws only what changed. `place()` stays across the whole window.

With `pictures` (`{ "sky": "sky.png", "road": { "image": "road.png", "repeat": true } }`) the shader also reads each
by its name, `vec4 picture_sky(vec2 uv)`, so one shader can lay a sky, far land and a road in one pass: a name of
lowercase letters, digits and `_`, a file beside `theme.json`, as many as the graphics card has texture units for (at least
seven: 8 in all on any, 16 or 32 on most; one past them reads blank and the log says so). Each is held whole with smaller copies of
itself (mipmaps): read far smaller than itself, it stays smooth. With `repeat` it is laid again past its edges, for a
tile read at `uv` beyond 0 to 1. They are read off the drawing thread: until one has come, its name reads blank. The
table of `frame.backdrop_sprites` can say which file a name is now. With them the shader is drawn over its `picture`,
or over a blank one when it has none.

With `picture` (`{ "image": "earth.png" }`, a `.png`, `.webp` or `.svg` in the theme's folder) the shader is also given
`vec4 picture(vec2 uv)`: that picture at `uv`, 0 to 1 across it, read anywhere, so a map can be wrapped round a globe.
It is held whole on the graphics card at its own size (a 4096×4096 picture takes 64 MB) and read again only when its
file changes; without a picture, or with a shader that reads the field, `picture` gives transparent black.

It writes a premultiplied colour: an alpha of 1 covers what lies under, an alpha of 0 adds its light to it, so moving
stars can lie over a still picture. Reading `time`, `since` or `pointer` makes it move: the surface is then drawn again
30 times a second, which costs more where the panels leave much of it to see.

Its keys besides those of `frame.post`:

| Key | Value | Meaning | Default |
|---|---|---|---|
| `picture` | `{ "image": "earth.png" }`, a `.png`, `.webp` or `.svg` of the theme's | A picture the shader reads anywhere with `picture(uv)`, held whole on the graphics card: a map wrapped round a globe | none |
| `pictures` | name: a `.png`, `.webp` or `.svg` of the theme's, or `{ "image": ..., "repeat": true }`; as many as the graphics card takes, at least 7 | Pictures the shader reads by name with `picture_<name>(uv)`, each held whole with smaller copies, so a picture drawn far away does not shimmer; `repeat` lays it again past its edges (a ground tile read with `uv` beyond 0 to 1) | none |
| `area` | `[x, y, width, height]`, 0 to 1 across the window | The part that moves: the rest is drawn once, only this part each frame | the whole window |

## `frame.backdrop_app`: a program behind the panels

A program of the theme's that stands behind the panels as a wlr-layer-shell background app (a film, a page, a
scene), run confined in the theme's folder while the theme is in force (see the backdrop shader above). A backdrop shader can draw it with `app(uv)`; without one that reads it, it takes the place of
the theme's backdrop. Where no panel is, it takes the pointer.

A list of up to 8 programs runs them all, started in that order, each confined on its own, stopped together (the
network confirmed once for all of them); what they show is one picture to `app(uv)`. Only the first is told `WHAYBENCH_BACKDROP_TABLE`: the
table of `frame.backdrop_sprites` is one program's to write. Where they overlap, which lies on top is the programs'
own doing (the wlr-layer-shell layer each asks for, and the order their windows come), not their place in the list:
keep them apart, or draw what must lie over the rest in one of them.

| Key | Value | Meaning | Default |
|---|---|---|---|
| `command` | text | The program: a file of the theme's folder, or one on the system's PATH (`python3`) | required |
| `args` | list of text | Its arguments | none |
| `env` | name: text | Variables set for it (`LD_PRELOAD` for gtk4-layer-shell) | none |
| `network` | `true` or `false` | It is given the computer's network (still confined otherwise), once the person confirms | `false` |

It is told where to write the table of `frame.backdrop_sprites` in `WHAYBENCH_BACKDROP_TABLE`, and the language
Whaybench shows (`en`, `ko`) in `WHAYBENCH_LANG`, to put its own words in it.

It runs inside bubblewrap (`/usr/bin/bwrap`), as Flatpak apps do: an empty home folder, no network (with
`network`, the computer's network and what names and certificates need), no other
processes, a fresh `/tmp` of 256 MB at most, the system's `/usr`, fonts and graphics devices read-only, and its own variables only
(those above, the theme's `env`, the language, `WHAYBENCH_SOUND` and the graphics settings Whaybench itself runs with). The screen comes
as one connection already open (`WAYLAND_SOCKET`), used once: the program itself connects with it, and a helper it
starts cannot connect again (run a second program as a second item of the list). It may draw behind the panels, never
open a window, type into a tab, drag something onto a panel or be the input method. Of the files it sees:

| Path | What | May write |
|---|---|---|
| the theme's folder, at its own path (the working folder) | the theme | no |
| `$XDG_STATE_HOME` | its own state (positions, choices), kept between runs | yes |
| `$WHAYBENCH_DATA_DIR/cache/theme-feed/focus.json` | the conversation in front: `{"sessionId", "state": "working"\|"waiting"\|"done"\|null, "title", "usage"}` (`sessionId` null while its tab has no session; `title` its name as the person, its map or Claude Code gave it, null without one), and `"agents": {"working", "waiting", "background"}`, how many agents work and wait across all sessions and how many subagents and handed-off tasks run | no |
| `$WHAYBENCH_DATA_DIR/cache/theme-feed/net.json` | `{"bytes": n}`: what the computer has sent and received, renewed each second | no |
| the folder of `WHAYBENCH_BACKDROP_TABLE` | the theme's own table of `frame.backdrop_sprites` (no other theme's) | yes |

Whaybench writes the feed for themes alone; nothing else of its data folder is there: not the conversations or what
was said in them, their maps, the projects or the person's files. A program given `network` shares the computer's
network, so it also reaches services running on the computer itself: those on `localhost` and the local sockets
that go by name only, such as the display server's or the session manager's. What it writes to its own folders is
not limited. Without bubblewrap the program
does not run and the log says so.

### Sound

A program has no way to the sound server: through it, it could hear the microphone and load the server's modules,
which reach past the confinement. It asks Whaybench instead, on a second connection already open, the file
descriptor in `WHAYBENCH_SOUND`: one line of JSON each, `{"play": FILE, "volume": 0 to 1}` (`volume` optional, 1).
`FILE` is a file of the theme's folder, named from it (`sounds/bell.ogg`) or whole, or one the program wrote to its
own state folder, named under `/state` (`/state/said.wav`); the path is checked when it is asked for, and one that
leads anywhere else through a link, or any other file, is not played (the log says so for a program's first such ask).
Whaybench plays it with PulseAudio's player (`paplay`) when a PulseAudio server answers, PipeWire's serving one too,
else PipeWire's (`pw-play`), in any format the player reads (WAV, OGG, FLAC). Up to four play at once and one starts
each 50 ms at most: one asked for beyond that is dropped. The volume is times the theme's sound volume
(`frame.sounds.volume`, which a theme may give without any turn sound; 50 without one) as it is at the moment of the
ask, so nothing plays while the person has it at 0. What plays stops with the theme's programs, and with a program
that ends. A sound made as it goes (a synthesiser, speech read out while it is made) is written to a file first and
then asked for. A line is 4 KB at most: a longer one is dropped.

```python
import json, os
sound = os.fdopen(int(os.environ["WHAYBENCH_SOUND"]), "w", buffering=1)
sound.write(json.dumps({"play": "sounds/bell.ogg", "volume": 0.6}) + "\n")
```

## `frame.backdrop_sprites`: pictures in space

Pictures placed in a space seen through a camera, each standing upright and turned to face it (billboards, as
Godot's Y-billboard and raylib's `DrawBillboardPro` with the world's up: looked at from above or below, a picture is
seen shorter): a road walked down, a flight between towers, a walk upside down. There is no ground in the
program: where the pieces stand and where the eye is are the table's. They are drawn over the backdrop shader at
`layer` in the list and under the ones above it and the panels, each frame from where the walk is, so the program the
theme runs only says what stands where.
That program (`frame.backdrop_app`) writes a table to the file in `WHAYBENCH_BACKDROP_TABLE` (write it beside and
rename it over, so it is never read half written); it is read again when it changes. Pictures are `<name>.webp` (else `.png`) in the
theme's `folder`, read off the drawing thread when a piece names them and let go when none does. With them the window
is drawn again every frame while the shader at their `layer` has its `motion` on (off, the walk and all that moves with
it hold still); a backdrop shader that reads `uniform float walked` (where the walk is, to move a road with them) or
`turn` goes on with them, the others are drawn only when they change.

| Key | Value | Meaning | Default |
|---|---|---|---|
| `folder` | a folder of the theme's | Where the pictures are, `<name>.webp` or `<name>.png` | required |
| `horizon` | 0 to 1 | Where the camera's line of sight meets the screen, a share of the height from the top (a lens shifted, not the camera turned) | 0.39 |
| `scale` | 0.05 to 4 | The lens: how tall 1 unit is at 1 unit ahead, a share of the height | 0.62 |
| `bend` | 0 to 1 | How what is far sinks on the screen, a share of the height per unit ahead (the curve of a world) | 0.0016 |
| `layer` | 0 to 8 | The backdrop shader they lie over, by its place in the list as written (`frame.backdrop_shader`; one left out for having no file gives its place to the next); past the last, over all | 0 |
| `far`, `near` | units | How far and how near a piece is seen (it fades in and out at both) | 26, 0.75 |
| `across_at`, `down_at` | `[x, y]`, shares of the window | Where the person moved the captions written across (subtitles) and down, from where the table puts them: a caption on the bare surface is taken with the mouse and moved, and the place is kept in the theme's settings | `[0, 0]` |

The table, in the table's own units. `camera` (all optional) is where the eye is (`position`), the point it looks at
(`target`, else straight ahead of `position` along `+z`) and which way is up for it (`up`): turned upside down by an `up` of `[0, -1, 0]`, flying by a high
`position`. The walk carries the eye and its target along `heading`. Without a camera, the eye is at `[0, 1, 0]`
looking along `+z` with `[0, 1, 0]` up: 1 above where pieces of `y` 0 stand. A piece stands at `x` across, `y` up and
`z` along, its foot there, upright in the world (its up the world's `[0, 1, 0]`, turned on the screen as the camera
turns). Looking along `+z` with `[0, 1, 0]` up, `+x` is on the right: a left-handed space, as the walking themes have
it (in three.js and raylib `+x` is on the left there).

```json
{ "camera": { "position": [0, 1, 0], "target": [0, 1, 1], "up": [0, 1, 0], "heading": [0, 0, 1] }, "pos": 12.5, "speed": 0.42, "at": 1764130000000, "light": [0.8, 0.85, 1], "mist": [0.1, 0.14, 0.23], "fog": 0, "lamp": 0.6,
  "pieces": [{ "n": "choga", "z": 18, "x": -2.4, "y": 0, "h": 1.7, "flip": false, "shadow": true, "breathe": false, "sway": 0,
               "glow": [[0.24, 0.62, 0.34, 1, 0.62, 0.22, 0.1]], "hang": 0 }] }
```

The walk was at `pos` at `at` (milliseconds since 1970) going `speed` a second; a new table moves it there gently.
With `cruise` its speed eases to that at `ease` a second (as `1 - e^(-ease t)`), so a start or a stop needs one write,
not one each moment; without it, it goes on at `speed`. `until` (milliseconds since 1970) is when the program writes
next: the walk is not carried past it, so a machine that slept or a program that stopped does not run the walk on into
an empty road. `period` folds the walk the shader is given (`walked`), so a walk of days keeps its precision: a whole
number of the road's repeats. It may also say how the look changes as the walk goes on, so the table need not be written while it does:

| Key | Value | Meaning |
|---|---|---|
| `turn` | `[from, to]`, places on the walk | The turn to the next look: the backdrop shader's `turn` goes from 0 to 1 between them, and `light` and `mist` to `light_next` and `mist_next` |
| `pictures` | name: a file of the theme's | Which file each of the backdrop shader's named pictures is now (a name the theme gives, a file beside `theme.json`): this look's and the next one's |
| `parameters` | name: number | Values for the backdrop shader's parameters (only those the theme gives) |

And what is drawn over the pictures, each by its own clock, so it too needs no writes while it moves:

| Key | Value | Meaning |
|---|---|---|
| `falls` | `[{ "n", "size", "fall", "drift", "shape", "spin", "swing", "thin", "ink", "tint", "blink", "band", "next" }]` | What falls or floats over the window, `n` of each (at most 200): `size` a share of the height, `fall` and `drift` shares of it a second, `shape` 0 a glow, 1 a flake, 2 a petal, 3 a leaf, 4 a bubble; `spin` and `swing` how it tumbles and sways, `thin` a fixed width (rain); `ink` and `tint` its two colours (`[r, g, b, a]`), `blink` a glow that comes and goes, `band` `"low"` or `"high"` for the lower half or the top of the window. One with `next` comes in with the turn, the others go out with it |
| `flights` | `[{ "n", "at", "secs", "dir", "y", "h", "fog", "bob" }]` | A picture of the folder crossing the sky from `at` (milliseconds since 1970) for `secs`, `dir` 1 left to right, its top `y` and height `h` shares of the window, `fog` how much of the mist it takes, `bob` (default true) whether it rises and falls a little. Lay a few minutes of them out ahead |
| `captions` | `[{ "columns" or "text" and "styles", "wrap", "layout", "at", "secs", "right", "top", "bottom", "size", "line", "gap", "most", "font", "fill", "halo", "metal" }]` | Words written down in columns from the right, as old books are, shown once for `secs` when the walk reaches `at`: the block's right edge `right` and top `top` shares of the window from its right and top, the letters `size` a share of its height in the `font` families (as CSS lists them), `line` and `gap` shares of the size, `most` its strongest opacity; filled with `fill`, a dark edge round them and a glow of `halo`; with `"layout": "across"` the columns are lines written across, each in the middle, as film subtitles, the last `bottom` (0.08) up from the window's foot; with `"metal": true` the fill is cast metal of that colour: bevelled, lit from above, a highlight and now and then a glint passing. Across, `text` in place of `columns` is WebVTT cue text (see below), its lines broken past `wrap` (a share of the window's width; 0, only at its new lines) |
| `burst` | `{ "at", "x", "y" }` | Light, coins and grains thrown up from a point of the window at `at`, falling away over four seconds |

#### Captions as WebVTT cue text

A caption written across can take `text` and `styles` in place of `columns`, as the W3C's WebVTT writes a cue and
styles it with `::cue`. The text keeps WebVTT's markup and its parser's rules: `<c.class>`, `<b>`, `<i>`, `<u>`,
`<v.class Speaker>`, `<lang xx>` (read, no effect), ruby `<ruby>base<rt>reading</rt></ruby>`, timestamps `<00:01.200>`
(`mm:ss.ttt` or `hh:mm:ss.ttt`); tags in lower case as written, an end tag closes only the innermost element of its
name, other tags are left out and their text kept, a `<` never closed takes the rest. `&amp;`, `&lt;`, `&gt;` and the
other references subtitles use (`&nbsp;`, `&hellip;`, `&mdash;`, quotes, `&#...;`) are read; so a plain `&` or `<` in a
line is written `&amp;` or `&lt;`. A new line breaks a line. Lines also break past `wrap` where Unicode's line
breaking (UAX #14) allows: between words, and between the letters of Japanese and Chinese; never inside a Korean word
(as CSS's `word-break: keep-all`, digits and Latin letters joined to it too, as a date or a word with its Korean ending) nor inside a ruby. A reading wider than its base widens the base. Written down, a
caption takes only the text's letters, in its own look.

`styles` maps `::cue(...)` selectors (written `.name` or `::cue(.name)`; `::cue` alone for all the text) to CSS
properties. Selectors: a tag (`b`, `v`, `rt`), classes (`.name`, `v.name`), a speaker (`v[voice="Romeo"]`), and
`:past` or `:future` after one or alone. CSS's cascade decides: more classes, attributes and pseudo-classes win over
fewer, then the later rule; colour, weight, slant, family and visibility are inherited, sizes and opacity are relative
to the parent's, decorations add up. Properties: `color` (any CSS colour: names, `#rgb`, `#rrggbbaa`, `rgb()`,
`rgba()`, `rgb(r g b / a%)`, `hsl()`; its alpha stays with that colour; else the caption's `fill`), `opacity`, `font-weight`, `font-style` (`italic`:
the letters slanted, the font's own italic is not looked for), `font-size` (`1.5em`, `150%`), `font-family`,
`text-decoration` (`underline`, `line-through`), `visibility` (`hidden`); `inherit` takes the parent's, `initial`
the caption's own. The caption's
`halo` and `metal` stay one for all of it.

`:past` and `:future` are WebVTT's: an element (text in a tag; text outside any is neither) is in the future while a
timestamp before it is still to come, and in the past once a timestamp after it has gone by, between them in neither.
Its look turns over 0.15 seconds. Only colour, opacity and visibility follow the time: size, weight, slant, family and
decorations are those it has at the end, so the lines do not move. The one difference from WebVTT: a timestamp counts
from when the caption comes, not from the start of a video. With `":future": { "opacity": 0 }` words or letters come
one after another; with `.k` coloured and `.k:future` in the colour before, they light up in turn as karaoke does.

```json
{ "layout": "across", "at": 120, "secs": 4, "wrap": 0.65, "size": 0.034,
  "text": "<c.who>Juliet:</c> <c>O Romeo,</c> <00:00.800><c>Romeo!</c> <00:01.600><c><i>Wherefore</i> art thou Romeo?</c>",
  "styles": { ".who": { "color": "#e8a24a" }, ":future": { "opacity": 0.25 } } }
```

| WebVTT | ASS (libass) | SAMI (.smi) | Here |
|---|---|---|---|
| `<c.x>` with `::cue(.x) { color }` | `{\c&HBBGGRR&}` | `<font color>` | `styles` `.x` `color` |
| `<b>` `<i>` `<u>` | `\b1` `\i1` `\u1` | `<b>` `<i>` `<u>` | the same tags |
| `font-size`, `font-family` | `\fs`, `\fn` | `<font size face>` | `styles` properties |
| `<ruby><rt>` | none | `<ruby><rt>` | the same tags |
| `<v Speaker>` | the Name field | none | the same tag |
| timestamps, `:past` / `:future` | `\k`, `\kf` karaoke | a SYNC for each step | timestamps and `styles` (letter by letter, no fill sweeping one) |
| line breaking by the browser (UAX #14) | `WrapStyle`, libunibreak | the player's | UAX #14 past `wrap` |

A piece may also say `from` and `until` (milliseconds since 1970): it fades in from the one and out by the other.
 `light` tints the pictures, `fog` (0 to 1) fades the far ones into `mist`, `lamp` lights the near ones warm. A
piece stands at depth `z` on the road, `x` to the side, `h` tall (its width from its picture); `flip` mirrors it,
`shadow` lays a soft shadow under it, `breathe` swells it slightly, `sway` bends its top in the wind, `glow` puts
lights on it (where across it, 0 to 1, how large for its height, the colour, how unsteady), and `hang` (-1 left, 1
right) makes it a branch reaching in from that edge overhead, drawn back as one passes under it.

## `frame.glass_shader`: a shader for what lies under a panel

A `.frag` file of the theme's that draws what shows through a see-through panel (`panel_blur`, `glass_blur`), instead of
the program's blur: a crystal that bends the picture at its bevelled edge, red and blue landing apart there, frost that
thickens toward a corner. It takes `shader`, `parameters` and `motion` as `frame.post` does and is held to the same
rules; only with a graphics card, and only on a flat panel: a panel turned by `frame.tilt` keeps the program's blur.
It lies under the panel, so it shows as much as the panel lets through (`panel_opacity`). Before its text the program
puts:

```glsl
uniform vec4 area;         // the panel's box across the window, 0 to 1: x, y, width, height
uniform vec2 px;           // the panel's size in pixels
uniform vec2 texel;        // one pixel of the window, 0 to 1
uniform float blur;        // the panel's blur in pixels: panel_blur, or glass_blur for a floating panel
uniform float radius;      // the panels' corner radius in pixels
uniform vec2 screen;       // the window's size in pixels
uniform float time;        // seconds, as in frame.post
uniform vec2 pointer;      // the mouse pointer over the window, 0 to 1 ((-1, -1) with motion 0)
vec2 place();              // where this pixel is across the panel, 0 to 1
vec2 on_screen();          // where this pixel is across the window, 0 to 1
vec4 behind(vec2 p);       // what lies under the panel at p (0 to 1 across the panel), blurred `blur` pixels, premultiplied;
                           // p past 0 to 1 reads beside the panel
vec4 behind_sharp(vec2 p); // the same, not blurred
float shape();             // 1 inside the panel's rounded box, 0 past it
```

A shader that does only `gl_FragColor = behind(place()) * shape() * alpha;` draws what the program draws. Each call
of `behind` reads seventeen pixels; a shader that reads `time` or `pointer` draws every glass panel again 30 times a
second. The pointer is where it is seen on the screen, also over panels turned by `frame.tilt`. What lies beside the
panel is there as far as twice the blur and 64 pixels more; read further, it is not kept up to date.

```json
"frame": { "panel_blur": 24, "glass_shader": { "shader": "crystal.frag", "parameters": { "bevel": 14, "bend": 10 } } }
```

## `frame.field_shader`: a picture drawn each frame from the last

A `.frag` file of the theme's that draws a picture a quarter of the window's size each frame from the one it drew the
frame before: water moved on by the wave equation, a fluid, a growth. The backdrop and glass shaders can read it, so a
wave seen on the surface bends what shows through the panels above it. It takes `shader`, `parameters` and `motion`
as `frame.post` does and is held to the same rules; only with a graphics card. It is drawn once per 1/30 s, however
fast the screen is drawn, so what moves in it keeps its speed (a slow frame catches up to three ticks). It moves
whether or not it reads the time; with `motion` 0 it keeps its last picture. A new field, a new size or another
field shader starts as still water: both numbers 0.5. Read its
slope a whole field texel apart (`1.0 / field_px`), or its coarse grid shows as squares. Before its text the program puts the backdrop shader's uniforms (the time, the agent, the pointer, the
panels, the day, the hands and the sound below) and:

```glsl
uniform vec2 px;           // the field's size in pixels, a quarter of the window's
uniform vec2 screen;       // the window's size in pixels
vec2 place();              // where this pixel is across the window, 0 to 1
vec4 previous(vec2 p);     // the field as it was drawn last frame at p, the texel there exactly
float unpack(vec2 v);      // two bytes (red-green or blue-alpha) as one number 0 to 1 in 65536 steps
vec2 pack(float x);        // the other way: write two numbers per pixel as vec4(pack(a), pack(b))
float panel_distance(vec2 at); // as the backdrop shader's
```

A backdrop or glass shader that reads `field` is then given `float field(vec2 p)`: the field's first number at `p` as
-1 to 1 (`p` across the window for the backdrop, across the panel for the glass), mixed from the four texels round it.

### The day, the hands and the sound

The backdrop shader and the glass shader are also given:

```glsl
uniform float day;         // the local time of day, 0 at midnight to 1: a sun that rises and sets with the person's
uniform vec4 clicks[4];    // the last four presses, newest first: x, y in window pixels, z seconds ago, w 1 for a press
uniform float typed;       // seconds since the last key
uniform float holding;     // 1 while a panel is dragged or resized
uniform float audio[16];   // what the speakers play, 16 touching bands from 40 Hz to 11 kHz, each 0 to 1
uniform float loudness;    // its overall level, 0 to 1
```

A shader that reads `clicks`, `typed`, `audio` or `loudness` moves (it is drawn again 30 times a second); `holding`
and `day` draw it again only when they change. If `parec` is missing or ends, the sound is nothing and it is tried
again after 30 seconds. The sound is the output's, never a microphone's, and it is read (with `parec`) only
while a shader in force reads `audio` or `loudness`; `motion` 0 silences it too.

## `frame.tilt`: panels turned out of the screen

The panels turned toward the window's middle and seen in perspective, as the screens round a cockpit face the one in
it: a panel on the left turns right, its outer edge nearer; one at the top turns down. A press lands where the turned
panel shows it. Dialogs and settings windows stay flat. Only with a graphics card.

One eye looks at them all, in front of the window's middle: a panel far out is seen a little from the side, and with
`thickness` its inner side shows. A panel turned far toward the eye faces it and shows its side less: for depth, keep
`angle` small and `depth` near.

```json
"frame": { "tilt": { "angle": 8, "depth": 1800, "pointer": 0 } }
```

| Key | Value | Meaning | Default |
|---|---|---|---|
| `angle` | 0 to 30 | Degrees a panel at the window's edge turns; one in the middle does not; 0 turns none | 0 |
| `depth` | 400 to 8000 | How far in front of the window the eye is, in pixels: nearer gives a stronger perspective | 1800 |
| `pointer` | 0 to 1 | How much the panels turn toward the mouse pointer as well | 0 |
| `bob` | 0 to 5 | Degrees each panel rocks by itself, as a board floating on water, each at a pace and phase of its own; with `angle` 0 the panels only rock | 0 |
| `bob_period` | 2 to 60 | About how many seconds a rock takes | 9 |
| `thickness` | 0 to 120 | How deep each panel is behind its face, in pixels: a slab whose sides show where the eye looks past a turned panel's edge, each side the panel's edge drawn back along it; 0 a flat sheet | 0 |
| `edge_shade` | 0 to 100 | How much darker the sides grow toward the back | 40 |
| `lift` | 0 to 300 | Pixels the panel in front stands out of the screen toward the eye, larger for it and with its shadow falling further; one held stands half as high again, the others lie on the ground; with `angle` 0 the panels only lift | 0 |
| `fall` | 0.2 to 10 | Seconds a panel takes to fall from `lift` to the ground, as under a weak gravity (the Moon's is about a sixth of the Earth's: slower falls, longer flights); it rises again on a spring of about the same pace. `frame.post.motion` 0 puts each at its height at once | 1.5 |
| `bounce` | 0 to 90 | Percent of its speed a falling panel keeps when it lands, rebounding | 30 |

Each turned panel is drawn whole off-screen, at the window's size, and shown through a pass of its own: it costs
memory on the graphics card and a little more each frame.

## `frame.sounds`: sounds for the agent's turns

Sound files of the theme's folder (`.wav`, `.oga`, `.ogg`, `.flac`), played when the chosen conversation's agent
starts a turn, ends one, or comes to wait on the person, as a sound theme names its events (freedesktop's sound
theme specification). Choosing another conversation plays nothing. Played as the programs' sounds are (see Sound).

| Key | Value | Meaning | Default |
|---|---|---|---|
| `turn_start` | file name | The agent starts a turn (not when it works on after a question or a permission) | none |
| `turn_end` | file name | The agent has finished | none |
| `waiting` | file name | The agent waits on the person (a question, a permission) | none |
| `volume` | 0 to 100 | How loud, the programs' sounds too; 0 silent. Offer it in `settings` (`frame.sounds.volume`) | 50 |

## `settings`: what the theme offers to set

A theme can offer its own settings: they show under Settings → Theme while the theme is in force, before the common
ones, and a change is kept in `settings.json` like any other. Each is a number the theme already has, or a choice
among values the theme lists.

```json
"settings": [
  { "key": "frame.overlay.opacity", "name": "Paper texture", "min": 0, "max": 60, "unit": "%" }
]
```

| Key | Value | Meaning |
|---|---|---|
| `key` | path | The number's place in this theme.json, under `base` or `frame`, such as `frame.overlay.opacity`; a key the theme does not have is not shown |
| `name` | text | Its name in English |
| `names` | language: text | Its name in other languages, by language code |
| `min`, `max` | numbers | The range it can be set in |
| `unit` | text | Shown after the name, up to 8 characters, such as `%` or `px` |
| `group` | text | Settings next to each other with the same `group` are shown on one row (a new row when the rest of the row is too short): a picture and its strength, side by side |
| `choices` | list | Instead of `min` and `max`: what can be chosen, each `{ "name": English name, "value": any value }`. The value goes at `key` and lies over the theme's own value there as `settings.json` does: a text, a number or `null` in its place, an object key by key, so an object choice names every key the theme's own value has (`null` for a part to take away). `key` can then also be `palette`: a colour combination, the colours of every name |

```json
{ "key": "palette", "name": "Colour combination", "choices": [
  { "name": "Night", "value": { "ink": "#e0def4", "line": "#eb6f92" } },
  { "name": "Day", "value": { "ink": "#575279", "line": "#b4637a" } } ] },
{ "key": "frame.backdrop.image", "name": "Pattern", "choices": [
  { "name": "Waves", "value": "waves.svg" }, { "name": "None", "value": null } ] }
```

The choice in force is the one whose value is there now. A colour changed in the common settings (a `base` or
`frame` key) lies over the colour combination chosen: the combination still shows as chosen, and Clear changes
takes the colour back.
A language add-on can name a setting `theme-<theme id>-<key>` and a choice `theme-<theme id>-<key>-<choice name>`,
`.` and spaces as `-`, lowercase: `theme-paper-frame-overlay-opacity`, `theme-paper-palette-night`.

**The pictures take the colours chosen.** In an SVG picture of the theme (`frame.backdrop`, `frame.overlay`,
`frame.ornament`), each `#rrggbb` that is a colour of the theme's own `palette` is drawn in the colour that name has
now, after a colour combination is chosen or a colour changed. Draw the pictures in the `palette`'s colours; when
several names have the same colour, the first of them is taken, so list the pictures' colours first.

## `settings.json`

Same shape, only some keys; it lies over `theme.json`. The program writes what the person changes in `Settings → Theme settings…` here; `Save as new theme…` makes a new folder from `theme.json` with these values in it, and the name typed goes in the language the person uses (`name` in English, else that language in `names`). Theme makers do not include it.
