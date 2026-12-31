# Changelog

All notable changes to Whaybench Puella are written here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [0.1.13] - 2026-12-31

### Fixed
- Under WSL a big window stutters less while much goes on in it, and takes less of the processor: its picture goes to
  the desktop straight. The graphics driver copied the whole of it several times for each frame.

## [0.1.12] - 2026-12-31

### Fixed
- A conversation compacted in the middle of a turn no longer shows as done while the agent works on: what waited for the
  turn's end went in early.
- A Claude Code turn that an API error ended shows as done at once: what waited for its end stayed back.

## [0.1.11] - 2026-12-31

### Added
- Questions Codex asks while it works on (`request_user_input_async`) show as cards in the answer panel
  too, one a question, also those answered in words only. The answer goes to Codex at once, in its own form, and its
  terminal takes the question off; answered in the terminal, the card goes. A card stays after Codex's turn ends, when
  the terminal's list is gone, until it is answered or closed or you send a new request. It comes to the front without
  taking the keyboard and holds up no other conversation's message.
- Several questions and permission requests waiting are cards side by side in the answer panel, with numbered labels at
  the right to choose between them; one not looked at yet is filled. Before, each waited behind the card shown.
- Apps inside are offered fifo-v1, so a game drawn with Vulkan (Godot, for one) has its pictures shown in order, one a
  frame. While the window is minimized, the pictures queued this way go on at about 10 a second, so an app waiting for
  their turn does not hang.

### Fixed
- The D-Bus library the keyring is reached with (zbus) is 6.10.0: a message from another program on the bus could cut
  Whaybench off from it or use up its memory (RUSTSEC-2026-0724, RUSTSEC-2026-0740).
- Antigravity stopped with Esc no longer counts as working: agy runs no hook then, so what was sent to the conversation
  next waited until a turn begun in its terminal ended. Its status line now settles the turn.

## [0.1.10] - 2026-12-23

### Added
- The input panel remembers the last 20 texts sent to each conversation, from the moment Enter is pressed, also
  when one did not reach it: ↑ in an empty field brings back the last one, again ↑ an older one, ↓ a newer one. They
  are kept in memory only, and a Briefsafe's go when it locks.

### Fixed
- In a long conversation (a transcript of GBs, such as one with many pictures), a request from the input panel no
  longer waits until a later turn: the end of a turn reads at most the last 64 MB of the transcript, so it is marked
  done in time.

### Security
- serde_json is updated to 1.0.157 (RUSTSEC-2026-0649, RUSTSEC-2026-0650, RUSTSEC-2026-0659).

## [0.1.9] - 2026-12-17

### Changed
- Whaybench no longer starts Codex with `--sandbox workspace-write`, so the sandbox and approvals set in the Codex
  settings of Whaybench's data folder (`codex/config.toml`, not `~/.codex`) are no longer overridden. Codex itself
  starts a folder it has not been told to trust read-only: there it asks before editing files and before Whaybench's
  commands (`whaybench-view` and the others) write their requests, until the folder is trusted.

### Fixed
- Codex's context and plan usage are read after each tool it runs, so they change while it works, not only when its
  turn ends.
- An agent's tab no longer closes by itself when its window is narrowed with a wide letter (Korean, Chinese,
  Japanese) at the end of a line: the terminal relay's screen library (vt100) is updated to 0.18.

## [0.1.8] - 2026-12-10

### Added
- A theme's program can play sounds: it asks Whaybench on the connection in `WHAYBENCH_SOUND` to play a file of
  the theme's folder or of its own state folder. It still has no way to the sound server, its microphone or modules.

### Fixed
- A panel's right-click menu, once closed, no longer stays on the screen of a panel moved out onto the WSLg desktop.

## [0.1.7] - 2026-12-06

### Fixed
- A panel's right-click menu no longer has WebKit's Back, Forward, Stop and Reload, which moved in the page's own
  history, not the answer panel's; a right-click on nothing opens no menu. Copy Link with Highlight on a selection
  shows in the chosen language.

## [0.1.6] - 2026-12-04

### Added
- Whaybench → About → Contact Whaybench: a new mail to support@dataocyan.com with the version and system filled in,
  in the mail service the browser panel uses, else in Gmail. The address is in the README too.

### Fixed
- A turn stopped with Esc is settled at once: text sent from the input panel goes in then, not a minute later, and
  the turn's permission and question cards leave the answer panel.
- An open menu (such as the answer panel's right-click menu) closes when Whaybench's window loses the focus; a press
  in another window of the desktop left it on the screen.
- Answer panel: an answered question card no longer stays in memory.
- Answer panel: a question card taller than its room shows its scrollbar all the time, not only while the
  pointer moves.
- Answer panel: a long choice on a question card wraps in a narrow panel rather than being cut at the right edge.
- Answer panel: Enter in a question card's line for another answer sends the letter still being composed too, and Enter
  on an option of a several-choice question sends what is checked, without checking that option again.

### Removed
- The one-time move of data from before the name Briefsafe (`projects/`, `addons/project-docs/`): the previous
  release made it.

## [0.1.5] - 2026-12-01

### Changed
- Projects are now called Briefsafes everywhere: the panel, its messages, the agents' instructions and the documents.
  The command `whaybench-project` is now `whaybench-briefsafe`, the data folder `projects/` is `briefsafes/` and the
  template add-ons' `addons/project-docs/` is `addons/briefsafe-docs/`. Data from before is moved at the first start,
  and a Briefsafe's own data when it is next logged in.

### Removed
- Projects of the older kind, without a folder of their own: sub-projects, `new --plain` and `--parent`, `move`,
  `tree` and `convert`, and the host's projects in **Reflect in project**.

### Added
- **+ Document** in an open Briefsafe: a document from one of the templates it copied when it was made, as the
  older kind of project had.

## [0.1.4] - 2026-11-30

### Added
- An Antigravity CLI (`agy`) add-on: conversations with the map, the session list, saved answers and question
  cards in the answer panel, and its context and plan usage (agy's status line and the notifications panel). Each
  Antigravity tab installs its agy plugin first. In a Briefsafe project, agy runs in the container, without its own
  sandbox, and signs in there. A first prompt from the input panel waits until agy waits for input.
- A project's Sessions tab says how to paste in a terminal (Ctrl+Shift+V), for an agent's sign-in code.
- An agent add-on's `setup`: a command run before each tab starts the agent, on the host or in the project's
  container. A Briefsafe container gets every agent add-on's program, not only Claude Code's and Codex's.
- An agent add-on's `args`, `resume` and `prompt` can name the Whaybench program and data folder with `{exe}` and
  `{data}`, as its settings templates can: for an agent whose permissions are given on its command line.

### Fixed
- A hidden conversation opened again is listed again at once, for an agent that runs no hook before its first
  prompt (Antigravity) too.
- `whaybench-view --help` and `whaybench-files --help` print their usage on standard output and succeed; they
  exited with an error, so an agent took the help for a failure.
- An add-on a new version brings to a Whaybench used before comes with all its files; before, only its first file
  came.
- The folders an agent's sandbox may write in (`ask`, `cache/subagents`) are made at start, not only once a Codex tab
  has opened.
- A hook that runs through an add-on's Python script notes the agent itself as the session's process, not the script.

## [0.1.3] - 2026-11-30

### Changed
- The input panel, while its tab is in front, stays above the other panels (settings windows and dialogs apart), so
  what is typed always shows.

### Fixed
- A conversation panel that was closed opens again where it was, after a restart too, not in the top right corner.
- A question card in the answer panel scrolls when it is taller than its room, and a divider between it and the answer
  can be dragged; before, a card taller than a short panel was cut off.

## [0.1.2] - 2026-11-30

### Added
- A skill for making themes with Claude Code comes with the context-map plugin (`/context-map:whaybench-theme`): every
  graphics feature of the theme format and how to use it, the shipped themes as examples, and how to build a walking
  story theme starting from (Test) Romeo and Juliet.
- (Test) Romeo and Juliet is CC0: copy, change and share it, or a theme made from it, freely (its fonts keep the SIL OFL).

### Changed
- A theme's programs behind the panels run confined, in bubblewrap: no network, no home folder, no other processes,
  and of Whaybench's data only what it writes for themes (`cache/theme-feed`): the conversation in front (its state,
  name and use), how many agents work, wait and run in the background, and the network total; never what was said. They draw behind the panels but can no longer type into a tab or act as the input
  method. Confined, they run without asking; a program that says `"network": true` gets the network once you confirm
  it when choosing the theme. Without bubblewrap no theme program runs; the installer adds the bubblewrap package. Characters moved in Chip Pals, Hero, Sortie! and Proscenium start from their first places once.
- Ubuntu is supported from 26.04, Debian from 13.

### Fixed
- A panel moved out onto the desktop no longer goes blank after its window is dragged to another monitor (seen under WSLg).
- Clear Sight's magnifier is on from the start (1.3 times); "Magnifier (1 = off)" in its settings still turns it off.
- Clear Sight's conversation terminals are in OpenDyslexic too, as its panels are (Atkinson Hyperlegible Mono after it).
- Clear Sight's raised letters no longer light their edges: the white and black double outline round small letters is gone.
- Windows Setup no longer stops at the Codex installer's question whether to start Codex now.

## [0.1.1] - 2026-11-29

### Fixed
- A theme brings its fonts (`fonts/` in its folder): Whaybench puts them in the person's font folder at its start, so
  Old Tale Road, Romeo and Juliet, Clear Sight, Sapphire Water and Hero, Sortie! draw their words on any system.
- Where no serif font is installed, a theme's "serif" no longer turns words into Greek letters and signs: a symbol
  font is taken only when the theme names it.
- Installing on Linux and on Windows (WSL) brings what the themes' own programs draw with (Python's GTK, the layer
  shell, Pillow) and Noto Serif CJK.

## [0.1.0] - 2026-11-29

### Added
- First release of Whaybench Puella, free to use under its terms of use (TERMS.md, in Korean TERMS.ko.md).
- Twelve themes come with it: those with pictures, sounds or a program of their own are in the release package and
  go into the data folder at the first start. Installing on Linux and on Windows (WSL) brings Python 3 and Node.js,
  which those programs run on.
