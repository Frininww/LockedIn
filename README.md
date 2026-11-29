# LockedIn

A desktop focus timer that force-quits distracting games while you study.

![LockedIn running a study session](docs/screenshot.png)

## Why I built it

I have noticed people my age being distracted from their studies by countless possibilities to play video games. It got to the point where people played games right in the computer science classes. I have created LockedIn in order to help others focus on their goals and help them improve their attention span.

## Features

- **Study sessions from 1 to 719 minutes** with a live MM:SS countdown.
- **Automatic blocking.** Every second LockedIn scans running processes and force-quits any game from the blocklist of about 1,500 Windows games.
- **No quitting early.** The LockedIn window cannot be closed until the session ends.
- **English and Russian interface**, chosen on the start screen.
- **Restartable sessions.** A new session can start right after the previous one ends.

## How it works

1. You choose a language and enter the session length in minutes.
2. LockedIn records the end time with `time.monotonic()`, so changing the system clock does not affect the timer.
3. Once a second it goes through all running processes with `psutil.process_iter()` and compares each name, in lowercase, with the blocklist.
4. A match is terminated with `process.kill()`. Processes that already exited or cannot be accessed are skipped.
5. The interface is built with [Flet](https://flet.dev). The timer loop runs as an async task, so the window stays responsive.

## Getting started

Requirements: Python 3 (developed with Python 3.14), [Flet](https://flet.dev) 1.0.5 and [psutil](https://github.com/giampaolo/psutil) 7.2.2.

**Windows**

```bat
git clone https://github.com/Frininww/LockedIn.git
cd LockedIn
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python blocker_prototype.py
```

**macOS and Linux**

```bash
git clone https://github.com/Frininww/LockedIn.git
cd LockedIn
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python blocker_prototype.py
```

The interface runs on macOS too, but games are blocked only on Windows for now.

## Usage

1. Close any games you have open. LockedIn will force-quit them when the session starts.
2. Choose English or Russian.
3. Enter how many minutes you want to study and press **Start the learning session!**
4. Study until the timer reaches zero. After that you can close LockedIn or start another session.

## Project structure

| Path | What it is |
|---|---|
| `blocker_prototype.py` | The app: interface, timer and blocking loop |
| `windows_processes.py` | Process names of about 1,500 Windows games (see Credits) |
| `requirements.txt` | Python dependencies |
| `licenses/arrpc-LICENSE` | License of the arRPC project, the source of the game list |
| `docs/screenshot.png` | Screenshot used in this README |
| `LICENSE` | License of LockedIn |

## Known issues

- On macOS nothing is blocked yet: the blocklist contains Windows `.exe` names only.
- The "Time left" label is not translated in the Russian interface.
- Browsers and messengers are not on the blocklist yet.
- Processes started with higher privileges cannot be closed and are skipped silently.

## Roadmap

- [ ] Add macOS support
- [ ] Edit the blocklist from the interface
- [ ] Optional blocking for browsers, Discord and Telegram

## Credits

- The game list comes from [arRPC](https://github.com/OpenAsar/arrpc) by OpenAsar (MIT License, Copyright (c) 2022 OpenAsar), which uses Discord's database of detectable games. A copy of the arRPC license is in [`licenses/arrpc-LICENSE`](licenses/arrpc-LICENSE).
- The list in `windows_processes.py` was filtered and compiled with ChatGPT from that data.
- The application code was written by me without AI.

## License

MIT. See [LICENSE](LICENSE).

## Author

Fedor Lushnikov · [fedorlushnikov.com](https://fedorlushnikov.com)
