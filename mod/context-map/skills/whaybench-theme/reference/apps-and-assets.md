# Programs behind the panels, pictures, sprites, licences

## A backdrop app (`frame.backdrop_app`)

What it is: a program of the theme's (`command`, `args`, `env`) run in the theme's folder as a wlr-layer-shell surface
on the background or bottom layer, pointed at Whaybench's window. It takes the surface's place unless a backdrop
shader reads it with `app(uv)`. It gets the mouse where no panel is, never the keyboard. Anything can be one: a scene,
a film (mpvpaper), a picture (swaybg), a page, characters, a dashboard.

Rules of the engine:
- It runs confined, at once, however the theme is chosen (`ctl theme`, `try-theme.sh`). One that needs the internet
  says `"network": true` and runs only after the person picks the theme from the menu and confirms, once for each
  theme. Changed files are read when the program next starts: choose another theme and back (a changed command,
  argument or variable starts it at once).
  Changing the theme stops the app; one that ends by itself is not started again.
- One texture: a backdrop shader reads the field, else the app, else the picture, never two.
- A GTK4 app with gtk4-layer-shell asks for the top layer unless told: set `Layer.BACKGROUND` (or BOTTOM), anchor all
  four edges, exclusive zone -1, and preload the library in `env` (`LD_PRELOAD` `libgtk4-layer-shell.so.0`, by
  name: the library lies in another folder on each system).
- It runs confined (bubblewrap): no home folder, no network (unless `network`), no other processes, and of the data folder only what
  the format's `frame.backdrop_app` table lists. Use `WHAYBENCH_DATA_DIR` and `XDG_STATE_HOME`, never a fixed path,
  and read nothing else of the person's. The screen connection is used once: a program that starts helpers which
  connect on their own (Chromium, Electron) gets no picture from them; give each its own item in the list instead.
  `/tmp` holds 256 MB at most.
- Up to eight backdrop apps share one picture under the panels; only the first is given `WHAYBENCH_BACKDROP_TABLE`, so
  the program that writes the table comes first, and the layer-shell layers decide what lies over what.
- Write the table whole and rename it into place, when the walk changes state or reaches a new part, not every
  frame: `cruise` and `ease` let Whaybench carry the walk on smoothly between writes, and `until` stops it on a table
  that is no longer being written.

How to build one well:
- Draw on the GPU: textures loaded once, each frame only moves and scales, paced by the frame clock
  (`add_tick_callback`). Redrawing the whole window with cairo each frame costs several times as much CPU (measure it
  on the target machine). Python's GIL makes more threads no help; moving drawing to the GPU is.
- Many pictures: one `Gtk.Widget` subclass that asks for no size (`do_measure` returns 0, 0, -1, -1) and draws each
  `Gdk.Texture` in `do_snapshot` with `snapshot.translate`/`scale`/`push_opacity`. Pictures as widgets size the window
  to themselves (nothing past them is drawn or clickable), a widget size changed every frame makes GTK reallocate the
  window's buffers each frame (a driver crash), and `Gsk.Transform.new()` returns None from Python, so chaining on it
  fails every frame. Keep each picture as four numbers (x, y, sx, sy) and an opacity.
- Pace the app at 30 frames a second at most: each new frame of the app redraws a backdrop shader that reads it, and
  the frame clock runs at the monitor's rate. With motion 0, draw once per size, change or setting, then stop.
- Run anything slow (a program, a file walk) off GTK's thread and hand the result back with `GLib.idle_add`. The
  first state read, and a switch to another conversation, are not events to react to.
- Things a person may want out from under the panels (figures, a title block): dragged where no panel is, sized with
  the wheel, places kept. Picking and dragging go through the inverse of any camera move; hold the camera still while
  something is dragged; keep an anchor of each thing (a foot) inside the window so nothing can be lost past an edge.
- Telling the backdrop shader what is near: draw far things (the plate, distant traffic) at 98% opacity on a
  transparent window (`window { background: transparent; }`) and near ones (figures, type) whole; the shader reads
  `app(uv).a` (near = `smoothstep(0.985, 0.997, a)`) and keeps its sky lights, sign flicker and lightning behind the
  figures.
- Keep mutable state (positions, preferences) outside the theme folder, under `XDG_STATE_HOME` (the theme's own folder there, kept between runs), written to a temporary file and renamed. Self-checks must not leave `__pycache__` in the folder
  (`python3 -B`).
- `Gio.ApplicationFlags.NON_UNIQUE`: a copy left by a Whaybench that died must not take the new one's place.
- Read live data defensively: clamp counters that can fall (an interface gone), skip malformed records, never let one
  bad input stop the timer. Sample data on its own slow timer (2 s), animate on the frame clock.
- Measures that mean something today: CPU %, memory used %, disk read+write MB/s (busy-time % means little on NVMe,
  which serves many queues), network MB/s.
- What to show of the agent: `<data>/cache/theme-feed/focus.json` `{"sessionId", "state", "title", "usage",
  "agents"}`, the conversation in front (the one whose state the shaders get as `agent`; `sessionId` null while its
  tab has no session yet, `title` null while it has no name: show a quiet default) and how many agents work, wait and
  run in the background across all sessions. The network: `net.json` `{"bytes": n}` beside it, as `/proc/net/dev`
  inside shows no traffic. Nothing else of Whaybench's data is there. Read them defensively, and check each value's
  type (a list or NaN where a number was expected) so one odd file cannot stop the refresh.
- Interaction as a desktop pet (oneko, Shimeji): characters wander in their own region, rest and breathe, move faster
  under load, react to a click, can be dragged and remember where they were put. A waiting agent should be seen.
- Prove it: a self-check mode that runs without a screen (`--once`: read values, assert ranges, walk the logic), then
  the widget code built off screen with a fake size, then the real screen
  (`scripts/try-theme.sh --shot`). Provoke states to see them (a test task record for "bg", a large direct write for disk).

## Pictures

- Prefer pictures made by script in the folder (SVG generators, ImageMagick, procedural noise); a variant is a re-run.
- Generated pictures: any image generator the person uses (a cloud service or a local one) works. Spell out the style,
  palette hex codes, view angle, size and "no text or logos". Show the first result before ordering the rest, so the
  style is agreed early; then several orders can run side by side. Keep the prompts in the theme's working folder and
  record the tool in the theme's `source`.
- A depth map: an image edit of the picture ("same framing, greyscale, white near, each thing one smooth tone, clean
  silhouettes, no texture"); lay it over the picture at half strength to check that things line up.
- Sounds can be synthesised with ffmpeg (`aevalsrc` decaying sines for a bell, `anoisesrc` filtered for a page).
- A program plays a sound by asking Whaybench on the connection in `WHAYBENCH_SOUND` (a line of JSON, `{"play": "sounds/x.ogg", "volume": 0.6}`): a file of the theme's folder or one it wrote under `/state`; it has no sound server of its own. See "Sound" in `addons/themes/README.md`.
- Characters: see "Original characters" in SKILL.md. Ask first for one design sheet (the character in three poses,
  same scale, not touching); it is the reference every later job attaches and the truth when frames disagree.
- A figure meant to move or be dragged: generate it alone on a flat key colour in the scene's camera and framing, and
  the scene as an empty plate. Choose the key from a colour the figure does not carry (chroma green, blue #0047BB, or
  magenta #FF00FF for a green or blue figure), key by how far that channel leads the others, and pull its spill down.
- A second character from a reference image tends to inherit its face and build. What helped once, not a recipe:
  saying what must differ (build, proportions, head size, the face), asking several jobs at once with one difference
  each and letting the person choose, and fixing only the face by an image edit when the rest was right. Name the
  parts that must be covered or plain, and where metal is allowed ("metal" alone tends to give armour). Light
  direction in an edit is hard to steer: check it and let the person decide.
- One rigid picture rotated about a pivot does not read as cloth in wind; animate cloth only with drawn frames.

### Animation frames from generated art

- Asking for "an N-frame loop" from nothing gives N near-copies that jitter. Instead (on a chroma key, not a transparent canvas):
  one approved seed frame; an edit canvas with the seed in the first slot; the whole strip generated in ONE edit
  request on a flat `#ff00ff` chroma-key ground, each frame's beat written out ("3 = top of the rise, head turns,
  visor glints"); one shared scale. Edits are drawn by the same pass as each other, so do not paste the seed back in as
  frame 1 unless it came from that pass: its details will differ.
- Keep each slot where it is when cutting (`scripts/sprites/cut_strip.sh strip.png N out/`), so motion drawn in the
  strip (a rise, a recoil) survives; re-anchoring every frame to its bottom erases it. The script keys the ground and
  despills only rim pixels that carry the key's tint, so purple or orange art inside the outline keeps its colour; count a key-like hue's
  pixels before and after any keying change to prove it.
- A scene list per state of the thing shown (rest, working, waiting, a one-shot for an event, and a return scene that
  ends on the rest loop's first frame); one strip per scene; a shared prompt file with the common rules (seed, scale,
  forbidden traits, checks) that every job reads, so parallel jobs build to one frame.

### Holding detail across frames

Generated frames drift in the small things a viewer locks onto: a part's size, a marking that comes and goes, a
highlight that turns into a tint. A general way to catch and fix it:

1. Pick landmarks: two or three features with a fixed, distinctive colour and size (a lit lens, a badge, a lamp, a
   stripe). Measure them in every frame: `scripts/sprites/feature_check.py --colour <hex> [--rank 1] frames...` flags a
   frame whose landmark differs from the median. A flag means look: a turn or something in front also changes it.
   One landmark of known size per scene also proves the scale matches the other scenes.
2. Look where numbers cannot: crop every frame around one landmark (so the crops line up although the body moves),
   set them side by side magnified on the theme's ground colour, and compare shape, colour and markings across the
   row. Do this for each part the eye goes to (head, hands, emblem).
3. Decide which variant is right from the design sheet, not from the majority of frames.
4. Fix the smallest way that works: a colour defect inside a known area by script (recolour only the offending hue
   inside a box placed relative to a landmark, sampling the replacement from the part itself); a shape or size defect
   by an edit of that one frame with a good frame attached as reference, pasted back in place with every pixel
   outside the part unchanged. Keep the original beside it until the person has seen the result.
5. Put the rule that would have prevented it into the shared prompt (e.g. "the helmet is plain white; glints only as a
   small spark"), so later scenes do not repeat it, and re-run the check on every new scene.

- Cutting a pose sheet by hand (poses side by side, not a strip of slots): cut at the emptiest column near each
  division (never at exact thirds: a pose may lean over), keep the sheet's shared rows so feet stay on one line, pad
  all poses to the widest part, and drop only small foreign bits touching a cut (a neighbour's steam puff). Then look
  at every pose on #ff00ff magnified: flaws such as eyes the same colour as the face are fixed by a script (fill inside
  an ellipse, only the matching colour) kept to run after the cut.
- A big subject can sit mostly off-screen so it shows through the gaps (a globe at 62% of the height, lower right).
- Video memory: a picture is held whole (8192² RGBA = 256 MB; GPUs differ in the largest size they take).
- Leave source sheets, generators and working files out of the installed theme with `.wbignore`.

## Licences and credit

- For a known look, find open-source or public-domain material, check the licence, record origin and licence in the
  theme's top-level `source` key (unknown keys are ignored, so it is safe). Adopt open formulas without adding
  dependencies.
