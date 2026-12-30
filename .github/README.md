<h1 align="center">Whaybench Puella</h1>

<p align="center"><i>/ˈwaɪ.bɛntʃ/, said like "why bench"</i></p>

<p align="center"><b>Working with AI does not have to look like a terminal with tabs down the left.</b></p>

<p align="center">In Whaybench Puella, a theme is not a coat of paint over the same tool.<br>
It is the way you and your agent work together, and it is open:<br>
anyone can make a theme, and each one can bring a different way of working.</p>

<p align="center">Want it lighter and easier to focus in? See <a href="https://github.com/Whaybench/whaybench">Whaybench</a>, the basic edition.</p>

<p align="center">
  <a href="https://github.com/Whaybench/whaybench-puella/releases/latest"><img src="https://img.shields.io/github/v/release/Whaybench/whaybench-puella" alt="Latest release"></a>
  <a href="/TERMS.md"><img src="https://img.shields.io/badge/terms-free%20to%20use-blue" alt="Free to use"></a>
  <img src="https://img.shields.io/badge/platform-Windows%20%7C%20Linux-lightgrey" alt="Windows and Linux">
</p>

<p align="center">
  <img src="/docs/images/whaybench.png" alt="Whaybench Puella: separate windows for the conversation map, the view panel showing a page the agent made, and the answer, around a themed main window with a Claude Code and a Codex session" width="900">
</p>

## Get started

### Windows

1. Download
**[WhaybenchSetup.exe](https://github.com/Whaybench/whaybench-puella/releases/latest/download/WhaybenchSetup.exe)**.
2. Run it. Windows warns about an unknown app: click **More info**, then **Run anyway**.
3. Wait while it installs everything. Windows may restart once; the setup goes on by itself.
4. Start **Whaybench** from the Start menu and sign in to Claude in the browser that opens in the middle of its window.

Needs an x86-64 PC with Windows 11, or Windows 10 21H2 or newer. Setup stopped with an error? See
[Installing on Windows: when the setup stops](/docs/windows.md).

### Linux

1. Install Whaybench:

   ```sh
   curl -fsSL https://github.com/Whaybench/whaybench-puella/releases/latest/download/install.sh | sh
   ```

   It finds what your Linux is missing and installs it for you: answer `y` and type your password.

2. Start it:

   ```sh
   whaybench
   ```

Needs an x86-64 PC with a Wayland desktop (Ubuntu 26.04 or newer, Debian 13 or newer), and [Claude Code](https://code.claude.com/docs) installed and signed in.

Ask your agent something and watch the map grow.

## Stop scrolling back

**Every decision, where you can see it.** The agent keeps a live map of the conversation: topics, open questions,
and every decision written as *question → conclusion (reason)*.

**From a decision to the answer behind it.** Open a node on the map and the replies where that topic was discussed
come up.

**No lost sessions.** Every conversation is named from its map, shows whether it is working, waiting for you or done,
and is searchable. Close the window, and every tab comes back as it was.

## Everything in one place

**See what the agent sees.** Pages, PDFs, pictures and a real Firefox tab open beside the conversation.

**The answer, front and centre.** The latest answer gets a panel of its own, clear of tool calls.

**Your layout, your look.** Drag panels, stack them as tabs, and pick a theme: light, depth, see-through panels and
glass included.

## Built to stay out of your way

**Your agent, unchanged.** Claude Code or Codex CLI runs in its terminal as usual, with your own login. Whaybench
calls an AI only when you choose something that needs one.

**Private.** No server, no account, no telemetry. Whaybench keeps its records on your computer.

## Between you and your AI

**Some things are for the two of you.** A talk about a client, an idea not yet out: give it a Briefsafe of its own. Where
your system allows it, its agents run in a container with that Briefsafe's folder, away from the rest of your files.

**Kept out of your other chats.** Whaybench gives a Briefsafe's map, memory and documents to that Briefsafe's conversations
only.

**Locked when you log out.** Where encryption is set up, its conversations, map and memory are encrypted on your disk.
Press one button to save its state, and go back to it when something goes wrong.

[What it needs, how it works, and what it does not protect](/docs/guide/briefsafe.md)

<p align="center">
  <b>Whaybench is free and made by one developer.</b><br>
  If it saves you time, a coffee keeps it growing.<br><br>
  <a href="https://ko-fi.com/whaybench"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Support Whaybench on Ko-fi"></a>
</p>

## Learn more

- [Get started: a first conversation in 15 minutes](/docs/getting-started.md)
- [Documentation](/docs/README.md)
- [About Whaybench: what it does, your data, FAQ](/README.md)
- [Using Codex CLI](/docs/guide/agents-and-add-ons.md)
- [Report a bug or suggest an idea](https://github.com/Whaybench/whaybench-puella/issues)
- [Contact by email](mailto:support@dataocyan.com)

<sub>Whaybench is an independent project, not affiliated with or endorsed by Anthropic or OpenAI.
Free to use under the [terms of use](/TERMS.md). © 2026 Dataocyan.</sub>
