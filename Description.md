# Dynamic Snake Game File Description

## 1. Purpose
This document explains the purpose of every planned file in the Snake Game project.

It describes:

- why each file exists
- what should be written inside it
- what role it plays in the project
- how it connects to other files

This file will work as the architecture guide for the project. While `requirement.md` defines what we want to build, and `implementation_plan.md` defines how we will build it step by step, this file explains how the whole project is organized internally.

## 2. Project Structure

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
|   `-- high_score.json
|-- assets/
|   |-- fonts/
|   |   `-- .gitkeep
|   |-- images/
|   |   `-- .gitkeep
|   `-- sounds/
|       `-- .gitkeep
|-- snake_game/
|   |-- __init__.py
|   |-- config.py
|   |-- game.py
|   |-- game_state.py
|   |-- engine.py
|   |-- board.py
|   |-- snake.py
|   |-- food.py
|   |-- obstacle.py
|   |-- score.py
|   |-- input_handler.py
|   |-- renderer.py
|   |-- persistence.py
|   `-- utils.py
`-- tests/
    |-- test_snake.py
    |-- test_food.py
    |-- test_collision.py
    |-- test_score.py
    `-- test_persistence.py
```

## 3. High-Level System Connection
The project is designed in layers so each file has a clear responsibility.

Main relationship:

`main.py` -> `game.py` -> `engine.py` + `renderer.py` + support modules

Support modules:

- `config.py`
- `game_state.py`
- `board.py`
- `snake.py`
- `food.py`
- `obstacle.py`
- `score.py`
- `input_handler.py`
- `persistence.py`
- `utils.py`

This means:

- `main.py` starts the application
- `game.py` controls the whole game flow
- `engine.py` updates game logic
- `renderer.py` draws the screen
- the remaining files support those main systems

## 4. Root-Level Files

### `main.py`
Role:
This is the entry point of the project.

What will be inside:

- pygame initialization
- application startup code
- creation of the main game object
- execution of the main loop
- safe exit logic

Why it exists:
Every application needs one clear starting point. We will launch the Snake Game from this file.

How it connects:

- imports `Game` from `snake_game/game.py`
- may import constants from `snake_game/config.py`
- starts the overall program flow

### `requirement.md`
Role:
This file is the Software Requirements Specification.

What is inside:

- project goals
- scope
- functional requirements
- non-functional requirements
- file plan
- acceptance criteria

Why it exists:
It defines the target product clearly before implementation.

How it connects:

- guides all development decisions
- acts as the source of truth for project requirements

### `implementation_plan.md`
Role:
This file is the execution roadmap.

What is inside:

- implementation order
- project phases
- checkpoints
- testing sequence
- risk control plan

Why it exists:
It helps us build the game in a safe order and reduce avoidable mistakes.

How it connects:

- translates `requirement.md` into action steps
- will be followed during implementation

### `Description.md`
Role:
This file documents how the project files are designed and how they connect.

What is inside:

- file-by-file explanation
- module relationships
- architecture flow

Why it exists:
It helps keep the project understandable, especially as the number of files grows.

How it connects:

- supports both `requirement.md` and `implementation_plan.md`
- acts as a project architecture reference

### `README.md`
Role:
This is the user-facing project guide.

What will be inside:

- project summary
- installation instructions
- run instructions
- controls
- dependencies

Why it exists:
Anyone opening the repository should quickly understand what the project is and how to run it.

How it connects:

- reflects the implemented state of the project
- should stay updated as development progresses

### `requirements.txt`
Role:
This file lists Python dependencies.

What will be inside:

- `pygame`
- `pytest`
- `black`
- `ruff`

Why it exists:
It allows the project environment to be installed consistently.

How it connects:

- used before running or testing the project
- supports all code files that depend on external libraries

### `.gitignore`
Role:
This file tells Git which files and folders should not be tracked.

What will be inside:

- `__pycache__/`
- `.venv/`
- `.idea/`
- `*.pyc`

Why it exists:
It keeps the repository clean and avoids committing temporary or machine-specific files.

How it connects:

- affects version control only
- does not affect runtime logic

## 5. Data and Asset Files

### `data/high_score.json`
Role:
This file stores the saved high score.

What will be inside:

```json
{
  "high_score": 0
}
```

Why it exists:
We need a simple way to save progress between game sessions.

How it connects:

- read by `snake_game/persistence.py`
- updated when the player reaches a new high score
- used by `snake_game/game.py` and `snake_game/score.py`

### `assets/fonts/`
Role:
This folder is reserved for custom fonts.

What will be inside:

- font files if added later
- `.gitkeep` at the beginning

Why it exists:
It keeps optional visual assets organized.

How it connects:

- may be used by `snake_game/renderer.py`

### `assets/images/`
Role:
This folder is reserved for image assets.

What will be inside:

- icons
- backgrounds
- menus
- `.gitkeep` at the beginning

Why it exists:
It provides a clean place for future visual assets.

How it connects:

- may be used by `snake_game/renderer.py`

### `assets/sounds/`
Role:
This folder is reserved for sound effects or music.

What will be inside:

- sound effects
- background music
- `.gitkeep` at the beginning

Why it exists:
It prepares the project for future polish.

How it connects:

- may later connect to game events such as food eaten, pause, and game over

## 6. Python Package: `snake_game`

### `snake_game/__init__.py`
Role:
This file marks `snake_game` as a Python package.

What will be inside:

- possibly empty content
- optional package-level exports later

Why it exists:
Without this file, Python package imports become less clear in a structured project.

How it connects:

- supports imports across all project modules

### `snake_game/config.py`
Role:
This is the configuration center of the game.

What will be inside:

- screen width and height
- cell size
- rows and columns
- colors
- FPS
- speed values
- score values
- file paths
- UI settings

Why it exists:
It prevents hardcoded values from being spread across many files.

How it connects:

- imported by `game.py`
- imported by `engine.py`
- imported by `renderer.py`
- imported by `board.py`
- imported by `score.py`

This file is shared by many modules because they all need access to game settings.

### `snake_game/game.py`
Role:
This is the main controller of the game.

What will be inside:

- game object/class
- state switching logic
- runtime object ownership
- restart logic
- main loop coordination

Why it exists:
The project needs one central controller that connects gameplay, rendering, input, persistence, and state management.

How it connects:

- receives startup control from `main.py`
- uses `game_state.py` for state values
- uses `engine.py` to update logic
- uses `renderer.py` to draw visuals
- uses `input_handler.py` to process inputs
- uses `persistence.py` to load and save high score
- owns objects from `snake.py`, `food.py`, `score.py`, and `obstacle.py`

This is the main coordination file of the project.

### `snake_game/game_state.py`
Role:
This file defines game states.

What will be inside:

- constants or enum values such as:
  - `MENU`
  - `PLAYING`
  - `PAUSED`
  - `GAME_OVER`
  - `EXIT`

Why it exists:
State management becomes cleaner and safer when all state values are defined in one place.

How it connects:

- imported by `game.py`
- used by `input_handler.py`
- referenced by `renderer.py` to decide what screen to draw

### `snake_game/engine.py`
Role:
This file handles the gameplay update logic.

What will be inside:

- update step logic
- movement sequence
- collision checks
- food handling
- score update triggers
- difficulty progression logic

Why it exists:
Game rules should be separated from screen drawing and startup logic.

How it connects:

- called by `game.py`
- uses `snake.py`
- uses `food.py`
- uses `obstacle.py`
- uses `score.py`
- uses `board.py`
- may use values from `config.py`

This file is the rule-processing core of the game.

### `snake_game/board.py`
Role:
This file represents the game board logic.

What will be inside:

- grid boundary helpers
- board size calculations
- valid position checks
- cell availability helpers

Why it exists:
Board rules should not be duplicated in many modules.

How it connects:

- used by `engine.py`
- used by `food.py`
- used by `obstacle.py`
- may use `config.py`

### `snake_game/snake.py`
Role:
This file defines the snake model and snake behavior.

What will be inside:

- snake body positions
- current direction
- move logic
- grow logic
- reverse-direction prevention
- self-collision detection

Why it exists:
The snake is the central gameplay entity and needs its own dedicated module.

How it connects:

- created and managed by `game.py`
- updated by `engine.py`
- drawn by `renderer.py`
- tested by `tests/test_snake.py`

### `snake_game/food.py`
Role:
This file defines food generation and food state.

What will be inside:

- current food position
- spawn logic
- valid placement checks
- support for future food types

Why it exists:
Food logic is separate from snake logic and should stay isolated for clarity.

How it connects:

- used by `engine.py`
- depends on `board.py` and available position logic
- drawn by `renderer.py`
- tested by `tests/test_food.py`

### `snake_game/obstacle.py`
Role:
This file manages obstacles.

What will be inside:

- obstacle positions
- obstacle creation rules
- placement validation
- future difficulty expansion hooks

Why it exists:
Obstacle logic adds complexity and should not be mixed directly into food or snake modules.

How it connects:

- used by `engine.py`
- validated with help from `board.py`
- drawn by `renderer.py`
- affects collision rules

### `snake_game/score.py`
Role:
This file manages score and progression.

What will be inside:

- current score
- foods eaten count
- level or speed stage
- high score state in memory
- score update methods

Why it exists:
Scoring and progression are separate concerns and should remain independent from rendering.

How it connects:

- updated by `engine.py`
- displayed by `renderer.py`
- connected to `persistence.py` for high score saving
- checked by `game.py` during game over or restart
- tested by `tests/test_score.py`

### `snake_game/input_handler.py`
Role:
This file converts keyboard input into game actions.

What will be inside:

- key mapping logic
- action conversion
- state-aware input routing

Why it exists:
Input logic becomes easier to maintain when kept separate from game update and rendering code.

How it connects:

- receives raw pygame events from `game.py`
- checks state values from `game_state.py`
- updates snake direction or game actions

### `snake_game/renderer.py`
Role:
This file draws everything visible in the game.

What will be inside:

- background drawing
- snake drawing
- food drawing
- obstacle drawing
- score and high score drawing
- pause overlay
- game over overlay
- menu screen drawing

Why it exists:
Visual output should stay separate from gameplay logic.

How it connects:

- called by `game.py`
- reads data from `snake.py`
- reads data from `food.py`
- reads data from `obstacle.py`
- reads data from `score.py`
- checks state from `game_state.py`
- uses settings from `config.py`

This file should display the current state, not change the current state.

### `snake_game/persistence.py`
Role:
This file handles saving and loading local data.

What will be inside:

- high score file loader
- high score file saver
- default data fallback
- invalid JSON handling

Why it exists:
Saving data should be isolated from gameplay logic.

How it connects:

- called by `game.py`
- exchanges high score data with `score.py`
- reads and writes `data/high_score.json`
- tested by `tests/test_persistence.py`

### `snake_game/utils.py`
Role:
This file stores shared helper functions.

What will be inside:

- random empty cell helper
- text centering helper
- small reusable utility functions

Why it exists:
Common logic should not be copied into multiple modules.

How it connects:

- may be used by `food.py`
- may be used by `renderer.py`
- may be used by `board.py`

## 7. Test Files

### `tests/test_snake.py`
Role:
Tests snake logic.

What will be inside:

- tests for movement
- tests for growth
- tests for reverse movement blocking
- tests for self collision

How it connects:

- verifies `snake.py`

### `tests/test_food.py`
Role:
Tests food logic.

What will be inside:

- tests for valid spawn
- tests for board boundary safety
- tests for non-overlap with snake

How it connects:

- verifies `food.py`
- may indirectly use `board.py`

### `tests/test_collision.py`
Role:
Tests collision logic.

What will be inside:

- wall collision tests
- self collision tests
- obstacle collision tests
- food collision tests

How it connects:

- verifies collision behavior in `engine.py`, `snake.py`, and related modules

### `tests/test_score.py`
Role:
Tests score logic.

What will be inside:

- score increment tests
- speed progression tests
- high score in-memory update tests

How it connects:

- verifies `score.py`

### `tests/test_persistence.py`
Role:
Tests local data save/load logic.

What will be inside:

- file loading tests
- missing file handling tests
- invalid JSON fallback tests

How it connects:

- verifies `persistence.py`

## 8. How Files Connect During Runtime
When the game runs, the connection flow should look like this:

1. `main.py` starts the program
2. `main.py` creates the main game controller from `snake_game/game.py`
3. `game.py` loads high score using `persistence.py`
4. `game.py` creates gameplay objects such as snake, food, score, and board helpers
5. `game.py` reads keyboard events and sends them through `input_handler.py`
6. `game.py` calls `engine.py` to update the rules of the game
7. `engine.py` updates snake movement, collision, food, score, and difficulty
8. `game.py` calls `renderer.py` to draw the correct screen
9. `renderer.py` reads the current state of snake, food, score, and game status
10. when game ends, `game.py` may use `persistence.py` to save a new high score

## 9. File Dependency Summary

### Direct Core Flow
- `main.py` depends on `game.py`
- `game.py` depends on almost all core modules
- `engine.py` depends on logic modules
- `renderer.py` depends on data from logic modules

### Shared Support Flow
- `config.py` supports many files
- `game_state.py` supports state-aware files
- `persistence.py` supports saved data
- `utils.py` supports small reusable operations

### Data Flow
- `snake.py`, `food.py`, `score.py`, and `obstacle.py` hold game data
- `engine.py` changes that data
- `renderer.py` displays that data
- `persistence.py` saves selected data

## 10. Why This Structure Is Good
This structure is useful because:

- each file has a clear responsibility
- the code is easier to test
- future updates are easier to add
- bugs are easier to isolate
- the project looks professional and maintainable

For a first project, this structure is strong enough to learn real project organization without becoming too complicated.

## 11. Final Summary
This file explains the architecture of the Snake Game project. Each file has a separate role, and the connection between files is intentionally designed so the project remains modular, readable, and expandable.

During implementation, this document should be used whenever there is confusion about:

- where a piece of code should go
- which file should control a feature
- how modules should communicate
- how to avoid mixing responsibilities
