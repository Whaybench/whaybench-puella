# Shaders

Five kinds, each a `.frag` of the theme with `shader`, up to 16 `parameters` (each a uniform float a setting can drive)
and `motion`. Before writing one, `grep -n` its section and "rules" in the format (`<data>/addons/themes/README.md`) for the exact
head the program puts before the text.

| Kind | Space | Owns | Main inputs |
|---|---|---|---|
| `frame.post` (or built-in `crt`) | one panel | the look over the content | `content(p)`, `blurred(p)` (with `blur`), `picture(p)`, `place()`, `px`, `on_screen()`, `front`, `role`, `agent`, `since`, `pointer`, `time`, `alpha` |
| `frame.backdrop_shader` | the window | the surface under the panels | `place()`, `size`, `panels[]`, `panel_count`, `panel_distance(at)`, `picture(uv)` or `app(uv)` (with `app_frame`) or `field(p)`, `day`, `clicks[4]`, `typed`, `holding`, `audio[16]`, `loudness`, `agent`, `since`, `pointer`, `time`; `area` |
| `frame.glass_shader` | under one flat panel | what shows through | `behind(p)`, `behind_sharp`, `shape()`, `blur`, `field(p)` |
| `frame.ornament_shader` | ornament picture | the ornaments' material and lamps (drawn only with `frame.light`) | `base()`, `lit()`, `normal()`, `matcap(n)`, `picture(uv)`, `part`, `front`, `agent`, `since`, light uniforms |
| `frame.field_shader` | quarter-size state | a simulation stepped each 1/30 s | `previous`, `pack`/`unpack` (2 numbers per pixel), `px` (the field's size); read by backdrop and glass as `field(p)`, whose size there is `field_px` |

## Rules (a broken one means the shader is silently not used; `theme check` compiles with glslang)

- GLSL ES 1.00, ASCII only, at most 16 KiB. No preprocessor line of any kind, no `while` or `do`, no `out`/`inout`
  parameters. `for (int i = 0; i < N; i++)` with constant
  N ≤ 64, at most 8 loops, not nested, only in `main`. `behind` and `panel_distance` not inside loops.
- Parameters: at most 16, names of lowercase letters, digits and `_` that do not repeat names the program provides
  (`step`, `content`, ...), values from -10000 to 10000.
- Output is premultiplied: alpha 1 covers, alpha 0 adds light. Fade by `alpha` only what the shader adds, and keep the
  content edge clean (a post shader ends multiplying by `alpha`).
- A shader using an input the running build lacks fails until Whaybench restarts.

## Several backdrop passes and named pictures

- `frame.backdrop_shader` may be a list of up to eight passes, drawn bottom first; each moving pass has its own control
  (`frame.backdrop_shader.1.motion`).
- Sky, far land and a repeating ground in one pass: named `pictures` (`picture_<name>(uv)`), smaller copies of each for
  what is far (mipmaps), `repeat: true` for the ground. Count on at least seven named pictures.

## Motion

- Reading `time`, `since`, `pointer`, clicks, typed or audio redraws 30 times a second; `day` and `holding` only on
  change; a field always ticks. Read `time` only when the effect really moves. Motion is detected from the source, so a
  zero-strength parameter can still keep a pass ticking: give each moving pass a real off switch, and motion 0 must
  still everything, the sweep included.
- Every strength at 0 leaves no trace of its effect: check what each helper returns for 0 (a halftone dot, a floor
  value, a `max` with a constant) and gate it (`step(0.001, v) * ...`). Every reaction is scaled by its own switch,
  including what it steers (an aim, a blink), not only what it brightens.
- `time` wraps at 3600 (use periods that divide 3600 and `mod` large offsets); `since` stops at 3600.
- "Ended" effects key on `agent < 0.5` with a small `since`, never on `since` alone (or they flash at start).
- Position is the integral of speed: write travel as `base * time + ∫boost(since)` (e.g. `104 * (1 - exp(-2.5 * since))`
  for a burst of 260 decaying at 2.5), never `time * speed`, which jumps by `time * Δspeed` whenever speed changes and
  reshuffles everything that moves. A boost term gated by a state drops out when the state ends (a jump of its whole
  travel), so let that happen under a cut or a flash. The pointer shifts layers (an offset), not their speed.
- `area` on a backdrop bounds what is redrawn each frame; the rest is drawn once with `time` 0.

## Patterns that work

- Lens flare: place it from a light whose position is known (a lamp in the app, a drone in the shader), in the
  light's own colour, sparse (a short streak and one or two faint ghosts on the line through the frame's middle). A
  flare made by smearing every bright pixel smears type and wide bright surfaces into stepped bands.
- A mask by colour (signs by saturation, sky by darkness) also catches everything else of that colour (lit piping, a
  lantern, type): narrow it by hue and by depth (`app(uv).a` from the app, see apps-and-assets.md) before animating it.

- Ink versus ground: compare a pixel's luminance with `blurred()`, flip polarity on light grounds, act only on clear
  contrast (about 0.12). Neighbour-sampling text effects must leave small Hangul holes open (test small CJK text).
- Mask every additive effect (bloom, haze, glints, grids) by `(1 - lum)` plus a "paper" term, so white pages and web
  views are not burnt or muddied. Anything drawn over content stays faint (a reflection at 0.09, not 0.18).
- One light across every panel: `on_screen()`, not `place()`.
- Focus by role: `live = max(front, float(role == 2.0 || role == 4.0))` (no bools in `max`, no int against float); panels in play get the full effect, others dim or cool.
- Agent state in the theme's own vocabulary, eased with `smoothstep(0, 3, since)`: working = tension or scan, waiting =
  a breathing alert, done = a flare fading in 1.5-6 s; all behind one "react" setting.
- Darken by multiplying, never by subtracting a hue; keep shadows in the theme's hue family; tint only on its trigger.
- Simulations: put events in as sources (a sound as a moving source, a press over 2 ticks so a late frame cannot miss
  it, the pointer only while moving or held); panels as walls with `panel_distance < 0`; slopes one whole field texel
  apart (`1.0 / field_px`) or squares show.
- Panels cast on the surface: `panel_distance(place() * px - offset)` for a shadow or caustic from a light.
- A picture on a sphere: several sources packed in one picture (day above, night below), 4 rotated-grid samples per
  pixel so a dense texture does not shimmer; tie it to the clock with `day`.
- Hash: use a sine-free hash (Hoskins hash12); `sin` hashes go blocky at large inputs on some GPUs.

## Sprite-sheet animation in a shader

- One `picture` holds every frame as square cells in a grid (an atlas built by a script that also documents the cell
  order); `cell(i, uv)` reads cell i, returning transparent outside 0-1 and clamping uv by about 0.6 texel (0.002 of a
  320 px cell) so linear filtering never bleeds a neighbour in. A wide picture (a ship) can fill several cells of a row.
- Frame index from the clock: `floor(mod(time * fps, n))` for a loop (fps * 3600 a multiple of n); a scene played once
  counts from `since` under its state. Chain scenes so one's last frame is the next one's first, and start the rest
  loop from the moment the one-shot ends (`since - end`, falling back to `time` once `since` tops out), so no cut jumps.
- A timeline per state: each part of a sequence owns a `since` window; check the windows meet exactly.
- Keep a character present across the states it belongs to (working, waiting, ending) rather than fading per state:
  `since` restarts at every change, so per-state fades blink at each transition. Let it cut in with a pose change.
- Effects that must reach far (a beam to a target, a long trail, a screen flash) are drawn by the shader between
  sprites, starting where the drawn effect leaves its cell (measure that row in the art); effect-only strips (an
  explosion) are separate cells the shader places on the target.
- A dark sprite on a dark sky: a rim light from four alpha taps (`a * (1 - min of neighbours)`) in a lit colour.
- Behind text, ease the scene down under panels: `mix(0.65, 1.0, smoothstep(-40.0, 0.0, panel_distance(p)))`, once,
  outside loops; a hard step draws the panel's edge through every flash. What moves fast (rain, sparks, dust) goes to
  0 there: on a see-through panel (`panel_blur` or `glass_blur` above 0) the glass, the theme's or the program's blur,
  shows what lies under it, and it would run behind the text.
- Splitting a picture into printing inks (riso, screen print, CMYK-like looks): inks multiply the paper, so in log
  space a colour is a sum of ink densities; solve each ink's amount by least squares over the three channels
  (`log(c / paper)` against `log(ink / paper)`). Matching the nearest of a few colours sends soft edges to the wrong
  ink. Treat what the source leaves empty (alpha 0) as bare paper, so nothing prints before the source arrives.
- A point of a picture the background app draws, in surface pixels: the app's window lies at `app_frame` (above the
  surface by the menu bar), so lay the app's own fit (cover, contain) over `app_frame.zw` and add `app_frame.xy`.
- `cast` is reserved in GLSL ES; a segment-distance helper needs `max(dot(d, d), 1e-4)` for the first, zero-length
  frame of a growing beam.

## A still picture given depth and life

- One picture per backdrop shader: pack what else it needs into the same file (colour above, a depth map below, white
  near; a mask or a night version the same way) with a script, and read each half with its own helper that clamps
  the seam.
- Depth parallax: the camera offset (a slow drift whose periods divide 3600, plus the pointer) shifts each pixel by its
  depth about a focus depth. Find the depth by stepping from near to far along the sight and stopping at the first
  depth the picture has there (parallax occlusion mapping, 24-40 steps in one loop), placed between the last two steps.
  A single or double lookup stretches every silhouette. The stepping treats a thing as a wall drawn back from its face,
  so beside thin near things it smears their edge: where the found depth disagrees with the picture's depth there, read
  again and take the thing itself or what lies behind it. Treating things as slabs of a thickness stripes at every
  blurred depth edge. Enlarge the picture by the largest shift so its edge never shows.
- The depth map decides the quality: one made from the picture with clean silhouettes; blobs drawn by hand cut across
  things and warp them. Grow near areas a pixel or two and blur lightly.
- What the shader draws into the scene (smoke, glare, sparks) is placed from its anchor as the anchor is seen, at the
  anchor's depth, not in the shifted picture's coordinates: there it rides with whatever lies behind it.
- Move a painted thing as the real one moves, part by part: a flame's foot stays on the wick, its length stretches
  and shrinks, only its upper part leans (by the square of the height). Sliding the whole shape sideways reads as wrong
  at once.
- A mask from the picture's own colour (the sky is where blue exceeds red) lets an added light pass behind things.
- One event, one formula: the same noise on the same clock in the backdrop, ornament and post shaders keeps a light
  source in step across all three (keep the copies marked as copies).
- Lights through panels: a glass shader that returns the blurred scene plus the sharp scene where it is bright
  (`behind_sharp`, a threshold, a gain) keeps the scene's lamps alive behind text without busy ground.
- A part of the picture can tell the agent's state (sand running only while working: darken the painted stream when
  idle, add moving grains when working).

## Debugging

- `smoothstep` edges ascend (`1.0 - smoothstep(a, b, x)` for a falling one): descending edges are undefined.
- An added effect that cannot be seen is first a strength problem: multiply it by 10-30 once and shoot.
- Pointer-driven effects: `whaybench ctl pointer X Y`, shoot at both extremes, compare crops of thin things.
- Something on the panels that looks drawn: switch the layers off one at a time (installed copy only). What survives
  every switch and goes when the panel is laid out again (change `pad` once) is stale content, not a shader.
- After applying, read Whaybench's log for shader errors. Switch the effect off before blaming a font or a value.
- Prove a subtle effect once with exaggerated values; prove motion with a series of shots; prove "nothing changed"
  with a pixel diff that allows for animation.
