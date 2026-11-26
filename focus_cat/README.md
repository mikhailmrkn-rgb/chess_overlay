# 🐾 Focus Cat

A little Burmese kitten that lives on your Windows desktop and helps you focus. It walks along the taskbar and climbs onto your windows. Click it and type in the **Ask anything…** box. Ask for help focusing and it starts a focus timer, then curls up next to it. If you open YouTube or Instagram during a focus session, the cat jumps onto that window and swats it away.

<p align="center">
  <img src="docs/preview.png" width="760" alt="Left: the kitten sitting on a dark 'Ask anything' chat box. Right: the kitten curled up next to a cream alarm clock showing 25:00 on the taskbar">
  <br><sub>Made from a simulated desktop (not a real screenshot)</sub>
</p>

The cat is a real cat, cut out of photos of my own kitten (see [`tools/make_sprites.py`](tools/make_sprites.py)).

## Download

Get **`Focus Cat.exe`** and double-click it. You don't need to install anything.

- **Releases:** push a tag named `focus-cat-v1.0` (or any `focus-cat-v*`) and GitHub attaches the .exe to a release.
- **Latest build:** open the **Actions** tab → **Focus Cat** → the newest run → *Artifacts* → **Focus-Cat-exe**.
- The .exe isn't code-signed, so Windows may show *"Windows protected your PC"*. Click **More info → Run anyway**.

## What it does

| | |
| --- | --- |
| **Click the cat** | Opens the *Ask anything…* box, and the cat hops on top of it. Press **Esc** or **Exit** to close it. |
| **Drag it** | Pick the cat up and drop it anywhere. It lands on the taskbar or on the top edge of a window. |
| **Double-click** | Pet the cat ♥ |
| **Right-click** (or the tray icon) | Focus / break / stop, *Call Kitty here*, *Nap time*, *Hide*, today's stats, Settings |
| **Focus session** | A small clock counts down on the taskbar while the cat naps beside it. Click the clock to pause it. When it ends there's a chime and a 5-minute break starts. |
| **Distractions** | During focus, if the window in front is YouTube, Instagram, TikTok, Reddit, X, Facebook, Netflix, Twitch… the cat runs over and minimizes it. You can change the list, or have it *just tell you off* instead. |
| **On its own** | It sits, wanders, explores your windows, peeks over the taskbar edge and dozes off. If you're away for 4 minutes it naps. It hides while a full-screen game or video is playing. |

Things you can type: `help me focus`, `focus 50`, `study for an hour`, `break`, `pause`, `resume`, `stop`, `how long left`, `stats`, `block reddit`, `unblock youtube`, `block discord.exe`, `what's blocked`, `nap`, `wake up`, `come here`, `your name is Mochi`. Some Russian phrases work too (`помоги сосредоточиться 40 минут`, `перерыв`, `стоп`).

### Ask it anything (optional)

Add a **Claude API key** in Settings (get one at [console.anthropic.com](https://console.anthropic.com/)). The cat then answers anything you type, in its own voice. It can also start and stop timers and edit its block list itself, e.g. *"I have an exam tomorrow, keep me off Reddit"*. It uses Claude Opus 5.5 with low effort to keep replies quick. Requests go out with Anthropic's server-side refusal fallback turned on (`fallbacks: "default"`).

The key is stored encrypted for your Windows account with DPAPI. The usage is billed to your Anthropic account. Without a key, all the commands above still work.

## Settings and files

Name, size, focus and break length, the distraction list and what the cat does about it, the chime, start with Windows, and the API key. Everything lives in `%APPDATA%\Focus Cat` (*Open app folder* in the menu).

**Use a different cat:** run `tools/make_sprites.py` on your own photos. Then put the resulting `cat.json` + PNGs in `%APPDATA%\Focus Cat\cat\`.

## Run from source / build the .exe yourself

You need Windows 10 or 11 and Python 3.10+.

| File | What it does |
| --- | --- |
| `Start Focus Cat.bat` | Installs `PySide6` + `anthropic` the first time, then runs `focus_cat.py` |
| `Build EXE.bat` | Builds `Focus Cat.exe` with PyInstaller in a private `build\` environment (2–4 min) |

## How it works

- **Windows:** frameless, see-through, always-on-top Qt windows. Windows only sends clicks to the cat's visible pixels, so the empty space around the cat never gets in the way.
- **Platforms:** a few times a second it lists the visible windows (`EnumWindows`, DWM frame bounds, cloaked and tool windows skipped). Each window's top edge is something to stand on wherever no window in front covers it. When you move a window the cat rides along. When you close it the cat falls.
- **Behaviour:** a small state machine in [`focuscat/sim.py`](focuscat/sim.py) (walk, jump arcs, gravity, squash and stretch, peek, sleep, swat). It's plain Python, so it's tested without a screen.
- **Distractions:** during focus it checks the foreground window's title and program name once a second.

## Tests

```bash
pip install PySide6-Essentials pytest
pytest tests          # on Linux: QT_QPA_PLATFORM=offscreen pytest tests
```

On every push GitHub runs the tests, builds the .exe on Windows and runs `Focus Cat.exe --selftest` on a real Windows desktop. The self-test starts the app, checks the see-through click-through window, types *"help me focus for 30 minutes"*, opens a fake *Instagram* window in another process and checks that the cat minimizes it. Its report and screenshots are kept as the **Focus-Cat-selftest** artifact.
