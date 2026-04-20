# Dynamic Snake Game

This project is a modular Python Snake Game built with `pygame`.

The repository is being developed in four phases:

1. Project Foundation and Setup
2. Core Playable Game
3. Full Game Experience
4. Testing, Polish, and Finalization

## Current Status
Phase 3 is complete. The game now includes menu, pause/resume, restart flow, state-based screens, high-score persistence, dynamic speed progression, and obstacle support.

## Planned Features
- Grid-based snake movement
- Food spawning and snake growth
- Score and high score tracking
- Menu, pause, and game over screens
- Dynamic difficulty progression
- Optional obstacle support

## Controls
- `ENTER` / `SPACE`: start from menu
- `W A S D` or arrow keys: move snake
- `P`: pause or resume
- `R`: restart after game over or win
- `ESC`: exit

## Project Structure
```text
Selenium/
|-- main.py
|-- requirement.md
|-- implementation_plan.md
|-- Description.md
|-- README.md
|-- requirements.txt
|-- .gitignore
|-- data/
|-- assets/
|-- snake_game/
`-- tests/
```

## Setup
Use Python `3.11` or `3.12` for best compatibility with `pygame` wheels on Windows.

Create a virtual environment, then install dependencies:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run
Launch the playable core game loop:

```powershell
python main.py
```

Phase 4 will focus on tests, polish, and final cleanup.
