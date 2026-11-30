# A walking story theme (the Old Tale Road kind)

A walk down a road through a story, part after part in the story's order. Each part has its own sky, far view and
ground; scenes stand by the road in perspective; as the walk comes up to a scene, its line shows as a film subtitle,
and the part's title larger above it. After the last part the first comes again. The walk follows the agent: it walks
while the agent works, stops while it waits for the person, and strolls otherwise.

Whaybench ships two of them. **Old Tale Road** is the finished one. **(Test) Romeo and Juliet** is the same engine kept
deliberately plainer: it is the one to take apart, change and break while you learn. Start from it. It is CC0 (public
domain dedication): copy, change and share it, or a theme made from it, as you like, with no credit needed. The fonts
in its `fonts/` folder keep their own licence (SIL OFL), in the `LICENSE.txt` beside them.

## How it is built

| Part | What it does | In (Test) Romeo and Juliet |
|---|---|---|
| `frame.backdrop_app` | A program of the theme writes, many times a second, a small table of what stands where and what is said (`WHAYBENCH_BACKDROP_TABLE`) | `node walk/story-walk.js` |
| `frame.backdrop_shader` with named `pictures` | Draws sky, far land and the road in one pass; the table swaps the pictures and parameters as parts change | `road.frag`, `sky-NN.webp`, `land-NN.webp`, `road-NN.webp` |
| `frame.backdrop_sprites` | Pictures standing on the ground in perspective, drawn by Whaybench from the table | `sprites/` (`sNN-k` scenes, `p-…` props) |
| Captions in the table | Subtitles as WebVTT cue text: `<i>`, `<c.class>` with `::cue` styles, ruby, karaoke timestamps | the lines in `walk/story.json` |
| `fonts/` | The fonts the subtitles and titles use, put where programs find them | Nanum Myeongjo |
| `settings` | What the person may move: walking on or off, night, softness, filters | in `theme.json` |

Read the `frame.backdrop_app`, `frame.backdrop_sprites` and captions sections of the format before changing the
program: they say exactly what the table may hold.

### `walk/story.json`

```
{ title, font?, lang, langs?, styles?,
  parts: [ { title, sky, land, road, night?, falls?,
             scenes: [ { n, h, w?, who, line, langs? } ],
             props:  [ { n, r, h } ] } ] }
```

- `parts` in story order; `sky`, `land`, `road` are the part's pictures (the road one repeats).
- `scenes`: `n` names a picture in `sprites/`, `h` its height in metres (1.75 for a standing person), `who` and `line`
  the subtitle in the story's `lang`; `langs: { en: { who, line } }` the same in other languages. English is the
  fallback for every language without its own.
- `props`: things scattered by the road (`r` width to height, `h` metres), the same each time the part comes round.
- The person's Whaybench language picks the texts, read when the program starts.

### `walk/story-walk.js`

The walk itself. At its top: `LENGTH` (how deep a part is), `SAY_AT` (how far before a scene its line appears) and
`CRUISE` (walking speed while working, waiting and done). How long a subtitle stays follows the spacing of the scenes
and the speed (between 1.6 and 4 seconds), so change those together. A scene's `w` is its width to height, which
keeps it clear of the road. With no `font` in the story, the subtitles take a Noto serif and sans stack: check every
language with the font it is really drawn in. `node walk/story-walk.js --once` checks the story and that
every picture it names is there, without a screen; `--at N` starts the walk N along, to look at one place, its props and
the turn to the next part.

## Making your own

1. Copy the installed theme to a folder of your own (not inside Whaybench's data folder) and give it a new id, leaving
   out the person's settings and Whaybench's own list of the files it installed:

   ```sh
   data=${WHAYBENCH_DATA_DIR:-${XDG_DATA_HOME:-$HOME/.local/share}/whaybench}
   mkdir -p ~/themes
   rsync -a --exclude settings.json --exclude .bundled.json "$data/addons/themes/romeo-juliet/" ~/themes/my-walk/
   ```

   Change `name` in `theme.json`.
2. Change one thing at a time and look after each, with `scripts/try-theme.sh ~/themes/my-walk`:
   - the story: edit `walk/story.json` (fewer parts, your own lines, another language in `langs`);
   - the pictures of one part (same names, or new names in the story), then a scene figure in `sprites/`;
   - the pace: `LENGTH`, `SAY_AT`, `CRUISE`;
   - the look of the subtitles: `styles` (`::cue` rules), the `font` and the theme's `fonts/`;
   - the shader: its `parameters`, then `road.frag` itself (rules in `shaders.md`);
   - things that fall or cross the sky (`falls`, see the format), sounds for the agent's turns.
3. Check before every look: `node walk/story-walk.js --once`, then `whaybench theme check ~/themes/my-walk`.
4. The program runs as soon as the theme is in force; `try-theme.sh` already shoots it. A changed program file is
   read when it next starts (another theme and back). A new font shows after Whaybench restarts.

## Getting it right

- **The story is the order.** Someone who never read it should follow the tale from the parts' titles and lines alone.
  Cut parts where the story turns and where the place changes; about 15 parts of 8 scenes read well.
- **The place is the stage.** Each part's sky, land and road follow where and when the scenes happen; two parts in one
  place share one look.
- **The same people.** Draw each character once as a reference sheet and give it to every scene they are in; a scene
  that drifts from its sheet is drawn again. Cut each scene's figures out of their ground: they stand in front of the
  part's own background.
- **Subtitles are for reading.** Short (a film subtitle, about 30 letters a line), white with a dark edge, low in the
  middle; check them on the brightest and darkest part.
- **Rights.** Use a story in the public domain and say which edition; a translation has rights of its own, so
  translate yourself when the existing one is not free. Record the source, the translation and how the pictures were
  made in the theme's `source`.
