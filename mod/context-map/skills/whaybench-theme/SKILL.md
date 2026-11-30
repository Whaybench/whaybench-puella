---
name: whaybench-theme
description: Make, restyle or polish a Whaybench Puella theme and see it on the real screen - its look, shaders, motion, sounds, fonts, live background programs, settings, and walking story themes like Old Tale Road. Use when asked to create or design a Whaybench theme from any style, idea or function, make a theme look better, add motion, reactions, sounds or a background app to one, or make a story or walking theme.
---

# Whaybench theme

A theme is one add-on folder; Whaybench only draws. Every picture, value, shader, sound, font, program and setting
comes from the theme. A theme is not a skin over the same tool: it is the way the person and the agent work together,
so let it show what the agent is doing and react to it.

## Where to look

| Need | Read |
|---|---|
| Every key, range and default; what each shader is handed | `reference/features.md` (one line each). After a Whaybench update, rebuild it: `python3 scripts/features.py` |
| The full format, with the rules each key follows | `<data>/addons/themes/README.md` (`<data>` is `~/.local/share/whaybench` unless set otherwise); `grep -n` a key there |
| What each layer is for, good values and traps | `reference/layers.md` |
| Writing any `.frag` (post, backdrop, glass, ornament, field) | `reference/shaders.md`, then the shader's section in the format |
| A program behind the panels, generated pictures, sprites, sounds, licences | `reference/apps-and-assets.md` |
| A walking story theme (the Old Tale Road kind) | `reference/story-walk.md` |

The themes Whaybench brings are working examples in `<data>/addons/themes/`; open the nearest before writing:

| Theme | Shows |
|---|---|
| Light, Dark | every depth setting without shaders: shadows, raised panels, gloss |
| Flat | the plainest base to copy |
| Wada Sanzo | colour combinations, surface patterns and ornaments offered as `settings` choices |
| Clear Sight | a functional theme: reading comfort first, its own fonts |
| Sapphire Water | glass that bends what lies under panels, a water simulation field, sounds |
| Cathode Vanitas | a whole look in post shaders (a tube screen), a candle-lit picture behind, carved frames |
| Proscenium | a stage: focus by panel role, a backdrop program with characters |
| Chip Pals | a backdrop program with sprites, live system metrics and the agent's state |
| Hero, Sortie! | a backdrop program with animated characters per agent state, a globe in the backdrop shader, its own fonts |
| Old Tale Road | a walking story: named pictures, sprites in perspective, subtitles, sounds |
| (Test) Romeo and Juliet | the same walking engine kept plain, to take apart and learn from (`reference/story-walk.md`) |

## How to think

- **An idea first, then the means.** Each theme has one idea a person can name (a material, a period, a behaviour, a
  need) and every layer serves it. Every effect at full, ornaments louder than content, text on busy ground and a
  texture that greys the text are signs that the idea is missing.
- **Real references, not invention.** Take 2-3 concrete references (a period, a craft, a standard, a physical
  phenomenon) and derive palette, shapes, motion and names from them. For a known look use open or public-domain work
  and record origin and licence in the theme's top-level `source`. Evoke a genre, never copy one work or character.
- **Original characters.** Generated art drifts toward the most famous work of its genre: name that work's signature
  traits as forbidden and give positive traits of your own (silhouette, head, markings, colours).
- **Physically plausible.** Build an effect as the real thing behaves (a tube's curve and glow, water's refraction and
  caustics, light from relief rather than painted). Show transparency by what a medium does to what lies under it.
- **Function decides.** Content (text, terminals, pages) stays legible on every panel, front and back; for a reading
  theme, contrast and type come first and no effect may dim the ink.
- **Hierarchy carries meaning.** Stronger effects belong on the front panel, the panels in play (`front`, `role`) and
  the agent's state; the rest is quieter. Calm inside the panels, bold on the frame and the surface.
- **Motion means something.** Tie each trigger to an event (the agent working, waiting, done; a click; a sound; the
  clock). Move small things over a still ground: a large area shifted even a few pixels reads as the screen shaking.
- **Built-in first.** Before calling something impossible, try it with what exists: a second picture packed into one
  file, a glass shader, a post shader on window coordinates.
- **Cost is stated, not feared.** Measure what a moving layer costs, say it, and offer a setting that turns it off.

## Order of work

1. **Brief.** Name the idea and its references, and a palette of 4-6 colours with roles (panel, text, accent,
   ornament, metal, surface). Offer a few directions in words with a recommendation; ask only what is left open.
2. **Draft** in a folder of your own outside the data folder, named by the theme's id (lowercase, digits, `-`). Start
   from the nearest example's `theme.json`; do not invent keys (unknown keys are ignored). Make every picture with a
   script kept in the folder, so a variant is a change of parameters; list working files the installed theme must not
   carry in `.wbignore`. Fonts the theme needs go in `fonts/` with their licences.
3. **Check:** `whaybench theme check <draft>` and fix every `floor:` line: text that does not read, files not there,
   settings that cannot show. With glslang (`glslangValidator`) installed it compiles the shaders too; without it a
   shader that breaks a rule is found only on screen, where it is not used. Then look on the GPU it is meant for.
4. **Try on screen:** `scripts/try-theme.sh <draft>` installs it, switches to it and takes shots; read the corner shot,
   then the whole. Theme files apply in about 2 s; a new font needs a Whaybench restart (ask the person). A backdrop
   program runs at once; one with `"network": true` only after the person picks the theme from the menu and
   confirms; then `try-theme.sh --shot <id>`.
5. **Prove what one still cannot show:** motion with shots a few seconds apart; a subtle effect once with exaggerated
   values; each agent state (working, waiting, done); light pages, dense small Hangul or CJK text, inactive tabs, the
   settings dialog.
6. **Compare** variants side by side, one change at a time (`magick a.png b.png +append`).
7. **Measure** anything that moves: `top -b -d 5 -n 2` with it moving and still.
8. **Hand over:** show the shots, ask what to keep, and put the person back on their own theme with
   `try-theme.sh --restore` unless they keep the new one.

## Cost model

Anything that moves redraws its layer 30 times a second (reading `time`, `since`, `pointer`, clicks, typed, audio, a
light sweep, tilt bob, a field, a backdrop program showing something new); `day` and `holding` redraw only when they
change. Glass over a moving surface re-blurs every frame; tilt and glass each add a window-sized pass; big pictures
cost video memory (8192² RGBA = 256 MB). Start static, add passes one at a time and measure each; give every moving
pass an off switch in settings; bound a moving surface with `area`.

## Settings

Offer the numbers a person would really move, named by what is seen, short, with `names` for other languages and
`min`/`max`; any shader parameter can be one (`frame.<x>.parameters.<name>`). Include the off switch of each moving or
costly layer: each moving layer has its own `motion`.

## Never

Change the person's other themes or their `settings.json`; restart Whaybench yourself; leave the person on a test theme
without asking; copy a picture, character, font or story you have no right to share.
