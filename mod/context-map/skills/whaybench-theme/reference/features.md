Whaybench theme graphics features, all of them, one per line.
Made by scripts/features.py from the theme format (addons/themes/README.md); run it again after a Whaybench update.
Section.key  [range]  meaning  (default). Shader lines: what that shader's head gives the theme's .frag.

== File format

== Top level
Top level.format  [number, now 1]  Version of this file format
Top level.name  [text]  Name in the menu, in English; without one, the folder name
Top level.names  [language: text]  The name in other languages, by language code
Top level.version  [text]  Version of the theme
Top level.license  [text]  The theme's licence as an SPDX identifier (Apache-2.0, CC-BY-4.0), or LicenseRef-<name> with its terms in the folder's LICENSE. Optional, for people who copy or pass the theme on; the program does not show it. A theme carries its own licence, apart from Whaybench's
Top level.palette  [name: colour]  Colours to call by name below
Top level.base  [see below]  The four base colours
Top level.frame  [see below]  Colours and sizes of the frame

== base: base colours
base.background  Background  (default #eff1f5)
base.surface  Quieter surfaces  (default #e6e9ef)
base.text  Text  (default #4c4f69)
base.accent  Emphasis, links, chosen rows  (default #1e66f5)

== base: fonts
base.font  Font of the panels: one family, or several separated by commas, the first that has a character drawing it (OpenDyslexic, KoddiUD OnGothic: Latin from the first, Hangul from the second)  (default sans-serif)
base.font_size  Its size in points, 6 to 24  (default 10)
base.title_size  Size of the title bar text in pixels, 8 to 32; the bar's height follows it (title_height)  (default 14)
base.title_height  Height of the title bar in percent of title_size, 140 to 300: lower it and raise title_size for larger text in a bar of the same height  (default 215.4)
base.title_font  Font of the title bar and tab text: one family, or several separated by commas as fontconfig takes them  (default sans)
base.title_weight  Its weight, 100 (thin) to 900 (black), as CSS font-weight; a variable font is set to it  (default 700)
base.title_spacing  Pixels added between the letters of the title bar text, 0 to 10: wide spacing reads lighter and more formal  (default 0)
base.terminal_font  Font of the conversation terminals  (default monospace)
base.terminal_size  Its size in points, 6 to 32  (default 12)

== frame: sizes
frame.outer  Between the window's edge and a panel  (default 0)
frame.gap  Between two panels side by side  (default 0)
frame.pad  Around the app inside a panel (left, right, below)  (default 0)
frame.radius  Corner radius of panels  (default 0)
frame.border_width  Panel border width  (default 0)
frame.shadow_size  Panel shadow size  (default 0)
frame.joint_width  Width of joint lines  (default 2)
frame.dock_dot_size  Diameter of the dot in the middle of a title bar that docks a panel  (default 10)
frame.dock_ring_size  Diameter of the five targets on each panel while one is docked  (default 48)

== frame: light and shadow
frame.shadow_drop  How far a panel's shadow falls below it, as a share of shadow_size; 0 keeps an even shadow all round  (default 0)
frame.back_lift  How high the panels behind stand against the front one: their shadow falls this share as far  (default 55)
frame.border_light  How much lighter a panel's border gets at the top  (default 0)
frame.border_shade  How much darker a panel's border gets at the bottom  (default 0)
frame.bar_gloss  How much lighter the upper half of a title bar is  (default 0)
frame.bar_shine  A bright line along the top of a title bar, inside the border  (default 0)
frame.bar_shade  A shade at the foot of a title bar, parting it from the panel  (default 0)
frame.surface_light  A light above the window's top middle, on the surface behind the panels  (default 0)
frame.surface_vignette  The surface darker towards the window's edges  (default 0)
frame.panel_light  The same light on the panels' frames  (default 0)
frame.panel_shade  The same darkening on the panels' frames towards the edges  (default 0)

== frame: opacity
frame.window_opacity  The surface behind the panels; below 100 the desktop shows through, where the desktop allows it  (default 100)
frame.panel_opacity  Every panel's frame, title bar and fill; its text and app content stay solid (an app that paints its own background, such as a web page, stays opaque)  (default 100)
frame.back_opacity  The panels other than the front one, on top of panel_opacity  (default 100)
frame.glass_blur  in pixels from 0 to 64 (default 0, no glass): a floating panel or dialog shows what lies under it blurred this far, where the panel is see-through.
frame.panel_blur  the same for every other panel (default 0): the surface, its backdrop and the panels behind show through blurred, a turned panel's (frame.tilt) in its turned shape. Each panel then draws what lies under it again whenever that changes; with a moving frame.backdrop_shader that is every frame, which a slow graphics card feels: offer it in settings so it can be set to 0.
frame.dock_refraction  in percent (default 0): the five docking targets enlarge what lies under them towards their middle, like a drop of water.

== frame: when joint lines show
frame.joint_show  [always]  Always  (default always)
    = active  While dragging a panel or border, or with the pointer on a border
    = never  Never

== frame: colours
frame.surface_top  Surface behind the panels, top  (default base.background)
frame.surface_bottom  Surface behind the panels, bottom (a gradient if different)  (default surface_top)
frame.panel  Inside of a panel  (default base.background)
frame.bar_top  Title bar, top  (default base.surface)
frame.bar_bottom  Title bar, bottom  (default bar_top)
frame.front_top  Title bar of the panel in front, top  (default bar_top)
frame.front_bottom  Title bar of the panel in front, bottom  (default front_top)
frame.border  Panel border  (default base.surface)
frame.front_border  Border of the panel in front  (default base.accent)
frame.tab_front  The tab in front  (default base.background)
frame.front_bar_text  Text on the title bar of the panel in front, and the chosen tab's  (default base.text)
frame.bar_text  Text on the other title bars and tabs  (default base.text softened toward the bar, still 4.5:1)
frame.shadow  Panel shadow  (default #00000040)
frame.shared  Line where panels join  (default #fe640b)
frame.wall  Line along the window's edge  (default #04a5e5)
frame.edge  The border about to be dragged  (default #d20f39)
frame.dock_dot  The docking dot  (default #e64553)
frame.dock_ring  The docking targets: soft circles, see-through toward their edge  (default base.accent at half)

== frame.ornament: pictures along the border and the title bar
frame.ornament.border  [ornament]  Laid along the panel's whole edge  (default none)
frame.ornament.bar  [ornament]  Laid along the title bar  (default none)
frame.ornament.front_border  [ornament]  border of the panel in front  (default border)
frame.ornament.front_bar  [ornament]  bar of the panel in front  (default bar)
frame.ornament.image  [file name]  An .svg, .png or .webp in the theme's folder; a name with / or starting with . is not read  (default required)
frame.ornament.slice  [1 to 4 numbers, 0 to 2048]  Where the picture is cut, from its top, right, bottom and left edge, in its own pixels (an SVG: its units)  (default required)
frame.ornament.width  [1 to 4 numbers, 0 to 256]  How wide each side is drawn, in screen pixels  (default slice)
frame.ornament.outset  [1 to 4 numbers, 0 to 128]  How far it reaches past the panel on each side  (default 0)
frame.ornament.repeat  [one of stretch, repeat, round, or two: across, then down]  How an edge fills its side: drawn out, tiled from the middle, or tiled with whole tiles only  (default stretch)
frame.ornament.fill  [true or false]  Draw the middle piece too  (default false)
frame.ornament.height  [file name]  A picture laid out like image whose light parts stand out, for frame.light; without one, the ornament's own light parts stand out and its dark lines sink  (default none)

== frame.light: light over the ornaments
frame.light.x/y  [-1 to 2]  Where the light is, as a share of the window's width and height; below 0 is above the top  (default 0.5, -0.2)
frame.light.height  [1 to 5000]  How high above the screen, in pixels: lower lights rake across the relief  (default 600)
frame.light.colour  [colour]  The light's colour, seen in the glints  (default #fff8e0)
frame.light.shade  [0 to 100]  How much slopes turn lighter or darker  (default 50)
frame.light.glint  [0 to 100]  How strong the glints are  (default 60)
frame.light.sharpness  [1 to 200]  How narrow the glints are  (default 24)
frame.light.relief  [0 to 64]  How steep the height is  (default 6)
frame.light.sweep  [0 to 1]  How far the light sweeps to each side and back, as a share of the window's width, like a follow spot; 0 keeps it still. The ornaments are then drawn again 30 times a second; frame.post.motion 0 stills it too. Only with a graphics card  (default 0)
frame.light.period  [4 to 3600]  Seconds the sweep takes there and back; one that divides 3600 never jumps  (default 60)

== frame.overlay: a picture over the panels
frame.overlay.image  [file name]  An .svg, .png or .webp in the theme's folder  (default required)
frame.overlay.opacity  [0 to 100]  How strong it is drawn; 0 draws nothing  (default 100)
frame.overlay.scale  [0.25 to 4]  Times its own size  (default 1)
frame.overlay.layout  [tile, scatter]  tile repeats it from the panel's corner. scatter lays it in hexagons, each turned and moved at random, blended where they meet, so no repeat shows (hex-tiling); it is laid once over the whole screen, anew with each theme or screen size, and each panel shows the part under it  (default tile)
frame.overlay.turn  [0 to 180]  With scatter: the hexagons turn in steps of this many degrees; 0 turns them to any angle  (default 0)

== frame.backdrop: a picture on the surface
frame.backdrop  the same keys as frame.overlay

== frame.post: a pass over the panels' content
frame.post.shader  [crt or a .frag file]  A shader of the program's, crt: a cathode ray tube after the one-pass CRT shaders (crt-geom, crt-lottes): a curved screen with black past its edge and a soft vignette, and red and blue landing apart from green. Or a fragment shader in the theme's folder (see below)  (default required)
frame.post.blur  [0 to 64]  For a file: the shader is also given the content blurred this many pixels far, for glows and halation  (default 0)
frame.post.picture  [as frame.overlay]  For a file: a picture of the theme's tiled over the content (image, scale), for the shader to mix as it likes: multiply, screen, a mask  (default none)
frame.post.motion  [0 or 1]  For a file that reads time, since or pointer, and for a sweeping frame.light: 0 stops it where it is, and its panels are no longer drawn again 30 times a second; offer it in settings so a person can still the theme  (default 1)
frame.post.parameters  [name: number]  For crt: curve (0 to 1, default 0.1), how much the picture bulges, and spread (0 to 8, default 1), how many pixels red and blue land apart from green. For a file: up to 16 numbers of its own, each a uniform float of that name

== A shader of the theme's own
A shader of the theme's own  uniform float alpha;  // the panel's opacity: fade what the shader adds by it (a border), not the content, so text stays solid
A shader of the theme's own  uniform vec2 px;  // the content's size in pixels
A shader of the theme's own  uniform float time;  // seconds, in steps of 1/30, back to 0 after an hour
A shader of the theme's own  uniform float front;  // 1 on the panel in front, 0 on the others
A shader of the theme's own  uniform float role;  // what the panel shows: 1 conversation, 2 answer, 3 input, 4 view, 5 map, 6 sessions and files, 0 other
A shader of the theme's own  uniform float agent;  // the chosen conversation's agent: 1 working, 2 waiting on the person, 0 neither (done, idle)
A shader of the theme's own  uniform float since;  // seconds since agent last changed, up to 3600; another conversation chosen, or motion 0, gives 3600
A shader of the theme's own  uniform vec2 pointer;  // the mouse pointer over the content, 0 to 1 across it; outside 0 to 1 it is off the panel; (-1, -1) with motion 0; where it last was in the window when it has left the window
A shader of the theme's own  uniform vec4 area;  // the content's place in the window, in pixels: x, y, width, height
A shader of the theme's own  uniform vec2 screen;  // the window's size in pixels
A shader of the theme's own  vec2 on_screen();  // where this pixel is across the whole window, 0 to 1: one light can run on from panel to panel; on a panel turned by frame.tilt, where it lies flat, so a light meets its edge a little apart
A shader of the theme's own  uniform float glow;  // one line like this for each parameter
A shader of the theme's own  vec2 place();  // where this pixel is in the content, 0 to 1
A shader of the theme's own  vec4 content(vec2 p);  // the content at p (0 to 1), premultiplied; read past the edge, the edge
A shader of the theme's own  vec4 blurred(vec2 p);  // the content blurred `blur` pixels far at p; without `blur`, the content
A shader of the theme's own  vec4 picture(vec2 p);  // the `picture` tiled over the content at p; without one, transparent

== frame.ornament_shader: a shader over the ornaments
frame.ornament_shader  uniform vec2 px;  // the ornament's size in pixels, past the panel by its outset
frame.ornament_shader  uniform float time;  // seconds, as in frame.post
frame.ornament_shader  uniform float front;  // 1 on the panel in front
frame.ornament_shader  uniform float agent;  // the chosen conversation's agent: 1 working, 2 waiting on the person, 0 neither
frame.ornament_shader  uniform float since;  // seconds since agent last changed
frame.ornament_shader  uniform float part;  // 0 the border, 1 the title bar
frame.ornament_shader  vec2 place();  // where this pixel is across the ornament, 0 to 1
frame.ornament_shader  vec4 lit();  // the ornament here as frame.light leaves it, premultiplied; transparent off it
frame.ornament_shader  vec4 base();  // the ornament here as drawn, unlit, premultiplied
frame.ornament_shader  vec3 normal();  // which way its surface faces here: x right, y down, z toward the eye; (0, 0, 1) where flat
frame.ornament_shader  vec4 picture(vec2 uv);  // the shader's `picture` (0 to 1 across it), laid 256 pixels square whatever the ornament's size; transparent without one
frame.ornament_shader  vec4 matcap(vec3 n);  // the picture as a lit sphere (a material capture, as Blender and ZBrush shade with one): what a surface facing `n` shows; a picture of a polished ball in a studio makes chrome
frame.ornament_shader  the same keys as frame.overlay

== frame.backdrop_shader: a shader over the surface
frame.backdrop_shader  uniform vec2 size;  // the window's size in pixels; `px` is the same
frame.backdrop_shader  uniform float time;  // seconds, as in frame.post
frame.backdrop_shader  uniform float agent;  // the chosen conversation's agent: 1 working, 2 waiting on the person, 0 neither
frame.backdrop_shader  uniform float since;  // seconds since agent last changed (3600 with motion 0)
frame.backdrop_shader  uniform vec2 pointer;  // the mouse pointer over the window, 0 to 1 ((-1, -1) with motion 0)
frame.backdrop_shader  uniform vec4 panels[16];  // the panels' boxes in window pixels (x, y, width, height), topmost first; a turned panel as the box it covers
frame.backdrop_shader  uniform float panel_count;  // how many of them there are
frame.backdrop_shader  uniform float panel_radius;  // their corner radius in pixels
frame.backdrop_shader  uniform vec4 app_frame;  // the background app's window on the surface in pixels (the topmost app that shows anything): x, y of its corner, width, height; an app laid on the whole window starts above the surface by the menu bar (the surface itself without an app): where the app lays a picture is found from it
frame.backdrop_shader  vec2 place();  // where this pixel is across the window, 0 to 1
frame.backdrop_shader  float panel_distance(vec2 at);  // how far `at` (window pixels) lies from the nearest panel's rounded box; below 0 inside
frame.backdrop_shader  vec4 picture(vec2 uv);  // the theme's picture (`picture`) at uv, 0 to 1 across it; transparent black without one
frame.backdrop_shader  vec4 app(vec2 uv);  // what the background app shows at uv, 0 to 1 across the surface; transparent black without one
frame.backdrop_shader  vec4 picture_NAME(vec2 uv);  // each named picture (`pictures`) at uv, 0 to 1 across it; past 0 to 1 again for one that repeats
frame.backdrop_shader  vec4 picture_NAME(vec2 uv, float blur);  // the same, softened: read from its smaller copies, 1 as soft as half its size
frame.backdrop_shader  uniform float walked;  // where the walk of `frame.backdrop_sprites` is, folded at the table's `period`; 0 without them
frame.backdrop_shader  uniform float turn;  // how far the table's turn to the next look has gone, 0 to 1; 0 without one
frame.backdrop_shader.picture  [{ "image": "earth.png" }, a .png, .webp or .svg of the theme's]  A picture the shader reads anywhere with picture(uv), held whole on the graphics card: a map wrapped round a globe  (default none)
frame.backdrop_shader.pictures  [name: a .png, .webp or .svg of the theme's, or { "image": ..., "repeat": true }; as many as the graphics card takes, at least 7]  Pictures the shader reads by name with picture_<name>(uv), each held whole with smaller copies, so a picture drawn far away does not shimmer; repeat lays it again past its edges (a ground tile read with uv beyond 0 to 1)  (default none)
frame.backdrop_shader.area  [[x, y, width, height], 0 to 1 across the window]  The part that moves: the rest is drawn once, only this part each frame  (default the whole window)

== frame.backdrop_app: a program behind the panels
frame.backdrop_app.command  [text]  The program: a file of the theme's folder, or one on the system's PATH (python3)  (default required)
frame.backdrop_app.args  [list of text]  Its arguments  (default none)
frame.backdrop_app.env  [name: text]  Variables set for it (LD_PRELOAD for gtk4-layer-shell)  (default none)

== frame.backdrop_sprites: pictures in space
frame.backdrop_sprites.folder  [a folder of the theme's]  Where the pictures are, <name>.webp or <name>.png  (default required)
frame.backdrop_sprites.horizon  [0 to 1]  Where the camera's line of sight meets the screen, a share of the height from the top (a lens shifted, not the camera turned)  (default 0.39)
frame.backdrop_sprites.scale  [0.05 to 4]  The lens: how tall 1 unit is at 1 unit ahead, a share of the height  (default 0.62)
frame.backdrop_sprites.bend  [0 to 1]  How what is far sinks on the screen, a share of the height per unit ahead (the curve of a world)  (default 0.0016)
frame.backdrop_sprites.layer  [0 to 8]  The backdrop shader they lie over, by its place in the list as written (frame.backdrop_shader; one left out for having no file gives its place to the next); past the last, over all  (default 0)
frame.backdrop_sprites.far/near  [units]  How far and how near a piece is seen (it fades in and out at both)  (default 26, 0.75)
frame.backdrop_sprites.across_at/down_at  [[x, y], shares of the window]  Where the person moved the captions written across (subtitles) and down, from where the table puts them: a caption on the bare surface is taken with the mouse and moved, and the place is kept in the theme's settings  (default [0, 0])
table written by the backdrop app: turn  [[from, to], places on the walk]  The turn to the next look: the backdrop shader's turn goes from 0 to 1 between them, and light and mist to light_next and mist_next
table written by the backdrop app: pictures  [name: a file of the theme's]  Which file each of the backdrop shader's named pictures is now (a name the theme gives, a file beside theme.json): this look's and the next one's
table written by the backdrop app: parameters  [name: number]  Values for the backdrop shader's parameters (only those the theme gives)
table written by the backdrop app: falls  [[{ "n", "size", "fall", "drift", "shape", "spin", "swing", "thin", "ink", "tint", "blink", "band", "next" }]]  What falls or floats over the window, n of each (at most 200): size a share of the height, fall and drift shares of it a second, shape 0 a glow, 1 a flake, 2 a petal, 3 a leaf, 4 a bubble; spin and swing how it tumbles and sways, thin a fixed width (rain); ink and tint its two colours ([r, g, b, a]), blink a glow that comes and goes, band "low" or "high" for the lower half or the top of the window. One with next comes in with the turn, the others go out with it
table written by the backdrop app: flights  [[{ "n", "at", "secs", "dir", "y", "h", "fog", "bob" }]]  A picture of the folder crossing the sky from at (milliseconds since 1970) for secs, dir 1 left to right, its top y and height h shares of the window, fog how much of the mist it takes, bob (default true) whether it rises and falls a little. Lay a few minutes of them out ahead
table written by the backdrop app: captions  [[{ "columns" or "text" and "styles", "wrap", "layout", "at", "secs", "right", "top", "bottom", "size", "line", "gap", "most", "font", "fill", "halo", "metal" }]]  Words written down in columns from the right, as old books are, shown once for secs when the walk reaches at: the block's right edge right and top top shares of the window from its right and top, the letters size a share of its height in the font families (as CSS lists them), line and gap shares of the size, most its strongest opacity; filled with fill, a dark edge round them and a glow of halo; with "layout": "across" the columns are lines written across, each in the middle, as film subtitles, the last bottom (0.08) up from the window's foot; with "metal": true the fill is cast metal of that colour: bevelled, lit from above, a highlight and now and then a glint passing. Across, text in place of columns is WebVTT cue text (see below), its lines broken past wrap (a share of the window's width; 0, only at its new lines)
table written by the backdrop app: burst  [{ "at", "x", "y" }]  Light, coins and grains thrown up from a point of the window at at, falling away over four seconds

== Captions as WebVTT cue text

== frame.glass_shader: a shader for what lies under a panel
frame.glass_shader  uniform vec4 area;  // the panel's box across the window, 0 to 1: x, y, width, height
frame.glass_shader  uniform vec2 px;  // the panel's size in pixels
frame.glass_shader  uniform vec2 texel;  // one pixel of the window, 0 to 1
frame.glass_shader  uniform float blur;  // the panel's blur in pixels: panel_blur, or glass_blur for a floating panel
frame.glass_shader  uniform float radius;  // the panels' corner radius in pixels
frame.glass_shader  uniform vec2 screen;  // the window's size in pixels
frame.glass_shader  uniform float time;  // seconds, as in frame.post
frame.glass_shader  uniform vec2 pointer;  // the mouse pointer over the window, 0 to 1 ((-1, -1) with motion 0)
frame.glass_shader  vec2 place();  // where this pixel is across the panel, 0 to 1
frame.glass_shader  vec2 on_screen();  // where this pixel is across the window, 0 to 1
frame.glass_shader  vec4 behind(vec2 p);  // what lies under the panel at p (0 to 1 across the panel), blurred `blur` pixels, premultiplied; p past 0 to 1 reads beside the panel
frame.glass_shader  vec4 behind_sharp(vec2 p);  // the same, not blurred
frame.glass_shader  float shape();  // 1 inside the panel's rounded box, 0 past it

== frame.field_shader: a picture drawn each frame from the last
frame.field_shader  uniform vec2 px;  // the field's size in pixels, a quarter of the window's
frame.field_shader  uniform vec2 screen;  // the window's size in pixels
frame.field_shader  vec2 place();  // where this pixel is across the window, 0 to 1
frame.field_shader  vec4 previous(vec2 p);  // the field as it was drawn last frame at p, the texel there exactly
frame.field_shader  float unpack(vec2 v);  // two bytes (red-green or blue-alpha) as one number 0 to 1 in 65536 steps
frame.field_shader  vec2 pack(float x);  // the other way: write two numbers per pixel as vec4(pack(a), pack(b))
frame.field_shader  float panel_distance(vec2 at);  // as the backdrop shader's

== The day, the hands and the sound
The day, the hands and the sound  uniform float day;  // the local time of day, 0 at midnight to 1: a sun that rises and sets with the person's
The day, the hands and the sound  uniform vec4 clicks[4];  // the last four presses, newest first: x, y in window pixels, z seconds ago, w 1 for a press
The day, the hands and the sound  uniform float typed;  // seconds since the last key
The day, the hands and the sound  uniform float holding;  // 1 while a panel is dragged or resized
The day, the hands and the sound  uniform float audio[16];  // what the speakers play, 16 touching bands from 40 Hz to 11 kHz, each 0 to 1
The day, the hands and the sound  uniform float loudness;  // its overall level, 0 to 1

== frame.tilt: panels turned out of the screen
frame.tilt.angle  [0 to 30]  Degrees a panel at the window's edge turns; one in the middle does not; 0 turns none  (default 0)
frame.tilt.depth  [400 to 8000]  How far in front of the window the eye is, in pixels: nearer gives a stronger perspective  (default 1800)
frame.tilt.pointer  [0 to 1]  How much the panels turn toward the mouse pointer as well  (default 0)
frame.tilt.bob  [0 to 5]  Degrees each panel rocks by itself, as a board floating on water, each at a pace and phase of its own; with angle 0 the panels only rock  (default 0)
frame.tilt.bob_period  [2 to 60]  About how many seconds a rock takes  (default 9)
frame.tilt.thickness  [0 to 120]  How deep each panel is behind its face, in pixels: a slab whose sides show where the eye looks past a turned panel's edge, each side the panel's edge drawn back along it; 0 a flat sheet  (default 0)
frame.tilt.edge_shade  [0 to 100]  How much darker the sides grow toward the back  (default 40)
frame.tilt.lift  [0 to 300]  Pixels the panel in front stands out of the screen toward the eye, larger for it and with its shadow falling further; one held stands half as high again, the others lie on the ground; with angle 0 the panels only lift  (default 0)
frame.tilt.fall  [0.2 to 10]  Seconds a panel takes to fall from lift to the ground, as under a weak gravity (the Moon's is about a sixth of the Earth's: slower falls, longer flights); it rises again on a spring of about the same pace. frame.post.motion 0 puts each at its height at once  (default 1.5)
frame.tilt.bounce  [0 to 90]  Percent of its speed a falling panel keeps when it lands, rebounding  (default 30)

== frame.sounds: sounds for the agent's turns
frame.sounds.turn_start  [file name]  The agent starts a turn (not when it works on after a question or a permission)  (default none)
frame.sounds.turn_end  [file name]  The agent has finished  (default none)
frame.sounds.waiting  [file name]  The agent waits on the person (a question, a permission)  (default none)
frame.sounds.volume  [0 to 100]  How loud; 0 silent. Offer it in settings (frame.sounds.volume)  (default 50)

== settings: what the theme offers to set
settings.key  [path]  The number's place in this theme.json, under base or frame, such as frame.overlay.opacity; a key the theme does not have is not shown
settings.name  [text]  Its name in English
settings.names  [language: text]  Its name in other languages, by language code
settings.min/max  [numbers]  The range it can be set in
settings.unit  [text]  Shown after the name, up to 8 characters, such as % or px
settings.group  [text]  Settings next to each other with the same group are shown on one row (a new row when the rest of the row is too short): a picture and its strength, side by side
settings.choices  [list]  Instead of min and max: what can be chosen, each { "name": English name, "value": any value }. The value goes at key and lies over the theme's own value there as settings.json does: a text, a number or null in its place, an object key by key, so an object choice names every key the theme's own value has (null for a part to take away). key can then also be palette: a colour combination, the colours of every name

== settings.json
