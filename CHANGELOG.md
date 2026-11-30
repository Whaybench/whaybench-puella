# Changelog

All notable changes to Whaybench Puella are written here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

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
