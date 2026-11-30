# Layers: what each owns, how to use it, what goes wrong

Choose the layer that owns an effect before writing it. Values marked "good" were judged on a real screen; judge again on yours.

## Frame: space, hierarchy, depth without shaders

- `outer`, `gap`, `pad`, `radius`, `border_width`: the layout's breathing room. The surface barely shows with a small
  gap; 40-70 px gaps let a backdrop read. Mood comes mostly from panel and text colour, not the background.
- Front and back: `front_border`, `front_top`/`front_bottom`, `front_bar_text` (and the ornament's `front_bar`) carry the full colours; the others are quieter. Front and
  back can tell a story (back in older bronze, front in gilt; back in black and white, front in early colour). The
  front panel is usually the input panel.
- Depth without shaders: `shadow_size`, `shadow_drop`, `back_lift`, `back_opacity`, `surface_light`,
  `surface_vignette`, `border_light`/`border_shade`, `bar_gloss`/`bar_shine`/`bar_shade`.
- The text input's background follows `bar_top` even where the bar picture covers it: keep bar colours dark and neutral
  enough to sit behind typed text.
- Keep the content background dark enough for terminal colours; a light grey screen spoils them.
- Flat accessibility baseline: every gloss, shade, blur and shadow 0, `border_width` 3, `joint_show: always`, a
  distinct edge colour.
- Brightness and comfort: large white panels tire; lower panel brightness first. Judge size and brightness on the
  person's own display (about 11 pt text and a 13 px title read well on a dark theme).

## Joints and docking

- `joint_show` (always, active, never), `joint_width` and the `shared`, `wall`, `edge` colours draw the lines where
  panels meet; `dock_dot`/`dock_ring` colours and sizes and `dock_refraction` (a water-drop lens) style the docking
  targets. Give them the theme's accent and material, and check them while dragging a panel.

## Type

- `base.font` is a comma list: Latin face first, a face for the other scripts the person writes after (Hangul, Han,
  Cyrillic ...). Check the fallback with `fc-match "<family>:charset=<a code point of that script>"` (`ac00` for
  Hangul). Judge a font on the languages really used side by side: a Latin-only font sets the word space.
- `title_font`, `title_weight`, `title_spacing`, `title_size`, `terminal_font`: type sets much of the mood.
  `title_spacing` also adds after the last glyph: look at tabs up close. Check the bar's text height after any font
  change. A font the theme needs goes in its `fonts/` folder (see the format), with its licence; fonts
  installed after Whaybench started show only after a restart.
- Large display type under a texture or print effect (misregistration, grain, soft edges): the effect fills a heavy
  face's small counters and the letters turn to blots. Lay the candidate faces side by side at real size on the
  theme's ground, then judge the winner through the effect on screen; prefer open counters for big titles.

## Ornaments (`frame.ornament`) and relief (`frame.light`)

- CSS border-image: draw the SVG on a grid, corners `slice`×`slice`, each edge a whole number of tiles,
  `repeat: "round"`. Band width with `outset` about half of it so it rides the edge.
- Size against real text, trying 2-3 widths: about 16 px reads as a thin line, 28-36 as a real frame, 40 can cover
  letters (36 with outset 20 was good for a bezel).
- Title bar: `slice: [0, N]`, `repeat: ["repeat", "stretch"]`, `fill: true`; nothing busy in the middle 60% of its
  height; small end pieces clear of the close button and tabs.
- Small repeated round details become beads or chains at band size: judge at 1:1 and drop what reads as something else.
- Relief and glints come from `frame.light` (x, y, height, shade, glint, sharpness, relief; `sweep`/`period` move it).
  Never paint lighting into the SVG (`feSpecularLighting` went muddy with grey boxes). A separate greyscale
  `ornament.height` (white stands up) decouples relief from colour: generate colour, back-colour and height SVGs from one
  profile function so they always line up. Relief 12 was too dark; start lower. Lower lights rake across relief.
- `frame.ornament_shader` (drawn only when `frame.light` is set) gives a material: `base()` unlit, `lit()` what the light leaves, `normal()`, `matcap(n)`.
  Metal = matcap × tint + `max(lit - base, 0)` for glints. A 256 px matcap squeezed into a thin title bar smears: check
  thin parts separately. Pixel positions the shader relies on (a lamp, a line) are named constants matched to the
  generator.

## Textures (`frame.overlay`) and the surface picture (`frame.backdrop`)

- Seamless: tile 3×3, process, keep the middle; or `-virtual-pixel tile` before each blur. Check the seam 2×2.
- Colour a texture from luminance through warm and cool ramps centred on the panel colour, so it sits on the panel
  instead of greying it. Alpha may depend on the content (stronger in deep shadows and highlights).
- Strength: 10-25%; 24% greyed text, 14% was right. Alpha may be baked into the PNG with opacity 100 (setting fades it).
- Repeats show because the engine tiles unrotated: make one repeat wider than a panel (about 1536 px), remove
  distinctive marks, or use `layout: scatter` (a shared window pattern). Period-aligned sizes for regular patterns
  (scan lines, masks). A subtle static overlay often does not read: move the idea into a shader.
- Large overlays cost on drag and resize (+24 ms at 1280×900, about double at 2560).

## Glass and opacity

- `panel_opacity` below 100 lets the surface show through panels while text stays solid (about 86% let a backdrop read).
  `panel_blur` blurs what lies under; `glass_blur` for floating panels; `window_opacity` for the desktop.
- `frame.glass_shader` replaces the blur on flat panels (`behind(p)`, `behind_sharp`, `shape()`, `blur`); it needs
  `panel_blur` and `panel_opacity` < 100 to show. Bend `behind()` outward at the rim (rim²) and split red and blue for
  dispersion; a rim light brighter on top reads as a bevel. Turned panels keep the built-in blur.
- Glass over a moving surface re-blurs every frame: always offer `panel_blur` 0.

## Tilt, lift, bob (`frame.tilt`)

- `angle`, `depth`, `pointer`: panels turned toward the eye (angle 8, depth 1800 read as cockpit screens).
  `thickness` barely shows (one eye in front of the window's middle sees the sides nearly head-on); do not lean on it.
- `lift`, `fall`, `bounce`: the front panel rises and falls under weak gravity; about 60 px reads as floating. A lifted
  panel grows toward the window centre: widen `gap` (70) and `outer` (48). Lift is capped at depth/2.
- `bob`, `bob_period`: panels rock as if floating. Check pointer-driven effects and hit targets on turned panels.

## Sounds (`frame.sounds`)

- `turn_start`, `turn_end`, `waiting`, `volume`: the theme's own short sound files for agent events. Offer volume.
  Output-audio analysis (`audio`, `loudness` in shaders) is a separate thing with its own switch.

## Settings and names

- `choices` on `palette` change the panels' colours and matching SVG artwork together: an SVG is recoloured where it
  uses a palette colour's exact hex value, and when two names share a value the first wins, so put the artwork's
  colour names first. Give a pattern and its strength the same `group`.
- Name settings after what is seen ("Glass frosting", "House lights down"), short, with `names` for other languages, and `min`/`max`.
  Check the settings dialog itself.
