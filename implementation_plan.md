# Dynamic Snake Game Implementation Plan

## 1. Purpose
This document is the execution plan for building the Dynamic Snake Game described in `requirement.md`.

The `requirement.md` file defines what we want to build.
This `implementation_plan.md` file defines how we will build it step by step with the correct order, file structure, checkpoints, and validation steps so we avoid unnecessary errors.

## 2. Implementation Strategy
We will build the game in small controlled stages.

The rule for this project is simple:

1. Build the foundation first
2. Build the playable core second
3. Add game states and persistence third
4. Add dynamic features after the base game is stable
5. Test every stage before moving forward

We will not build everything at once.
We will only move to the next stage after the current stage is stable.

## 3. Main Technical Decisions
These decisions are fixed for version 1 unless we deliberately change the requirements later:

- Language: Python
- Library: `pygame`
- Testing: `pytest`
- Data storage: JSON
- Architecture: modular package structure
- Game type: desktop 2D grid-based Snake Game
- Entry point: `main.py`

## 4. Implementation Rules To Avoid Errors
These rules must be followed during implementation:

- Do not put all logic in `main.py`
- Do not mix rendering logic with game rules unless necessary
- Do not add advanced features before the basic game loop works
- Do not create assets as a dependency for the first playable version
- Do not create obstacle logic before basic food and movement logic are stable
- Do not move to the next phase without testing the current one
- Keep constants in `config.py` instead of hardcoding values in multiple files
- Keep save/load logic isolated in `persistence.py`
- Keep pure logic testable without requiring the full game window

## 5. Final Project Structure We Will Build

```text
Selenium/
|-- main.py
|-- requirement.md
|-- implementation_plan.md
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

## 6. Execution Order Overview
We will follow this order:

1. Project Foundation and Setup
2. Core Playable Game
3. Full Game Experience
4. Testing, Polish, and Finalization

This order is designed to reduce dependency problems.

## 7. Phase-by-Phase Plan

### Phase 1: Project Foundation and Setup
Goal:
Prepare the project structure so implementation starts cleanly.

Files to create or update:

- `README.md`
- `requirements.txt`
- `.gitignore`
- `data/high_score.json`
- `snake_game/__init__.py`
- empty module files inside `snake_game/`
- empty test files inside `tests/`
- `snake_game/config.py`

What we will do:

- Create folders: `data`, `assets`, `snake_game`, `tests`
- Add placeholder `.gitkeep` files for asset folders
- Add dependency list
- Add initial high score JSON file
- create centralized configuration in `config.py`
- define the initial technical skeleton without implementing gameplay yet

What `config.py` should contain:

- Window width and height
- Grid cell size
- Grid row/column calculation
- Colors
- FPS
- Initial snake length
- Initial movement speed
- Maximum speed
- Score per food
- Speed increase thresholds
- Font sizes
- File paths for data and assets

Why this phase matters:

- It prevents hardcoded values from spreading across the project
- It makes balancing the game easier later
- It gives us a stable structure before gameplay code starts

Checkpoint before moving on:

- All planned folders exist
- Python package structure is valid
- No missing directories from the approved structure
- No magic numbers duplicated in future files
- All modules can import settings from `config.py`

### Phase 2: Core Playable Game
Goal:
Build the first working version of the Snake Game.

Main files:

- `snake_game/board.py`
- `snake_game/snake.py`
- `snake_game/food.py`
- `snake_game/score.py`
- `snake_game/engine.py`
- `snake_game/renderer.py`
- `snake_game/utils.py`

What we will implement:

- Grid boundary logic
- Coordinate representation
- Snake body storage
- Direction tracking
- Move operation
- Grow operation
- Reverse-direction protection
- Self-collision detection
- Food spawn generation
- Empty-cell validation
- Score increase on food eaten
- Foods eaten counter
- Tick-based update order
- Collision checks
- Game over trigger logic
- Base board rendering
- Snake rendering
- Food rendering
- Score display

Important implementation rules:

- Store positions as `(x, y)` tuples aligned to grid cells
- Keep movement logic independent from rendering
- Food must never spawn on the snake body
- `renderer.py` should display the current game state, not control gameplay rules
- Lock the update order early to avoid movement and collision bugs

Recommended update order in `engine.py`:

1. Read pending direction
2. Move snake
3. Check for death collision
4. Check food collision
5. Apply score and growth
6. Update difficulty if needed

Checkpoint before moving on:

- Snake can move correctly in all four directions
- Reverse movement is blocked
- Body updates correctly after movement
- Food spawns only in legal positions
- Score updates correctly
- Growth is triggered correctly after food consumption
- Snake, food, and text render correctly
- The game window updates smoothly
- UI text remains readable
- No collision order bugs found in basic testing
- The game is playable even if advanced screens are not ready yet

### Phase 3: Full Game Experience
Goal:
Convert the playable prototype into a complete game experience.

Main files:

- `snake_game/game_state.py`
- `snake_game/input_handler.py`
- `snake_game/game.py`
- `snake_game/persistence.py`
- `snake_game/obstacle.py`
- `main.py`

What we will implement:

- State enum or constants
- Main menu flow
- Playing state
- Pause state
- Game over state
- Exit behavior
- Keyboard action routing by state
- Main application loop
- Load JSON data
- Create default high score data if file is missing
- Save new high score safely
- Handle invalid JSON safely
- Dynamic speed progression
- Maximum speed cap
- Level or speed display
- Optional obstacle introduction after score thresholds
- Improved UI screens for menu, pause, and game over

Responsibilities by file:

- `game_state.py`: state definitions
- `input_handler.py`: convert raw key presses into actions
- `game.py`: manage the state transitions and own game objects
- `persistence.py`: save and load high score safely
- `obstacle.py`: add extra challenge after the core game is stable
- `main.py`: initialize and start the application

Implementation priority:

1. Progressive speed first
2. Obstacle system second

Reason:

- Speed scaling is lower risk
- Obstacles add more collision and spawn complexity

Important rule:

- Save logic must not crash the game if the file is missing or broken

Checkpoint before moving on:

- Game launches from `main.py`
- Menu appears
- Start game works
- Pause/resume works
- Game over screen works
- Restart works
- Exit works
- High score loads on startup
- New high score saves after game over
- Missing file recovery works
- Difficulty increases gradually but remains playable
- Obstacles do not overlap with snake or food
- Game still feels fair

### Phase 4: Testing, Polish, and Finalization
Goal:
Stabilize the project and prepare the final version.

Files to implement:

- `tests/test_snake.py`
- `tests/test_food.py`
- `tests/test_collision.py`
- `tests/test_score.py`
- `tests/test_persistence.py`
- `README.md`

What we will test:

- Snake movement
- Reverse direction blocking
- Growth logic
- Food placement validity
- Collision rules
- Score updates
- Speed progression
- High score file handling

Important testing rule:

- Test logic modules directly
- Avoid depending on full `pygame` rendering in unit tests where possible

What we will finalize:

- fix bugs discovered during testing
- remove dead code
- improve naming if needed
- add run instructions
- add control instructions
- add a short project summary

Manual verification checklist:

- Open game
- Start from menu
- Move in all directions
- Eat multiple foods
- Confirm growth
- Confirm score increases
- Confirm speed increases
- Pause and resume
- Trigger self collision
- Trigger wall collision
- Trigger obstacle collision
- Restart after game over
- Exit cleanly
- Relaunch and verify high score persists

Checkpoint before completion:

- Core logic tests pass
- No known critical bug remains untested
- All major gameplay flows work end to end
- Code is readable
- File structure matches plan
- README is accurate

## 8. File Creation Order
To avoid dependency confusion, we should create files in this order:

1. `requirements.txt`
2. `.gitignore`
3. `data/high_score.json`
4. `snake_game/__init__.py`
5. `snake_game/config.py`
6. `snake_game/board.py`
7. `snake_game/utils.py`
8. `snake_game/snake.py`
9. `snake_game/food.py`
10. `snake_game/score.py`
11. `snake_game/engine.py`
12. `snake_game/renderer.py`
13. `snake_game/game_state.py`
14. `snake_game/input_handler.py`
15. `snake_game/persistence.py`
16. `snake_game/obstacle.py`
17. `snake_game/game.py`
18. `main.py`
19. test files
20. `README.md`

## 9. Dependency Plan

### Required Dependencies
- `pygame`

### Development Dependencies
- `pytest`
- `black`
- `ruff`

### Planned `requirements.txt`
Recommended content:

```txt
pygame
pytest
black
ruff
```

## 10. Data Plan

### Local Data File
We will store only simple local data in:

- `data/high_score.json`

### Initial Content

```json
{
  "high_score": 0
}
```

### Rules
- Never store complex unnecessary state in JSON for version 1
- Only store what the current version truly needs

## 11. Module Responsibility Map

### `main.py`
Starts the game.

### `snake_game/game.py`
Controls overall application flow.

### `snake_game/engine.py`
Runs gameplay update logic.

### `snake_game/renderer.py`
Draws everything.

### `snake_game/snake.py`
Owns snake data and snake behavior.

### `snake_game/food.py`
Owns food placement logic.

### `snake_game/score.py`
Owns scoring and progression state.

### `snake_game/persistence.py`
Owns save/load behavior.

### `snake_game/input_handler.py`
Owns keyboard mapping and state-based actions.

## 12. Error Prevention Checklist
Before merging any implementation step, we must verify:

- The new file has one clear responsibility
- Constants are not duplicated unnecessarily
- Logic modules are not tightly coupled to rendering
- File imports are clean and not circular
- Data file handling has a fallback path
- Input handling does not allow illegal reverse movement
- Food spawn logic prevents overlap
- Game loop order is consistent
- Restart logic fully resets runtime state
- Pause logic freezes updates but not the program window

## 13. Known Risk Areas
These areas need extra care:

### Risk Area 1: Snake Body Update Logic
Common bug:
The head moves correctly but the body update order becomes wrong.

Prevention:

- Test movement with several consecutive steps
- Test growth immediately before and after movement

### Risk Area 2: Collision Timing
Common bug:
The game checks collision before or after movement at the wrong time.

Prevention:

- Lock the update order early
- Write unit tests for wall and self collision

### Risk Area 3: Food Spawn Overlap
Common bug:
Food appears inside the snake or obstacle positions.

Prevention:

- Generate food only from valid empty positions
- Test with a long snake

### Risk Area 4: Restart State
Common bug:
Old score, speed, or snake body remains after restart.

Prevention:

- Rebuild runtime objects cleanly on restart
- Avoid partial reset logic

### Risk Area 5: High Score Persistence
Common bug:
Broken JSON causes crash at startup.

Prevention:

- Add safe default handling in `persistence.py`

## 14. Implementation Milestones

### Milestone 1
Phase 1 complete: project skeleton exists, imports correctly, and configuration is centralized.

### Milestone 2
Phase 2 complete: the game is playable with movement, food, growth, collisions, scoring, and base rendering.

### Milestone 3
Phase 3 complete: full game flow works with menu, pause, restart, persistence, and dynamic difficulty.

### Milestone 4
Phase 4 complete: tests pass, gameplay is verified manually, and documentation is ready.

## 15. Definition of Done
The implementation will be considered complete when:

- All required project files exist
- The game launches from `main.py`
- The snake moves correctly
- Food spawns correctly
- Score and growth work correctly
- Game states work correctly
- High score saves and loads correctly
- Dynamic difficulty is active
- Basic tests pass
- README explains how to run the game

## 16. Working Sequence We Will Follow
The exact sequence we should follow from now on is:

1. Complete Phase 1: create folders, base files, dependencies, and configuration
2. Complete Phase 2: implement board, snake, food, score, engine, and base rendering
3. Complete Phase 3: implement state management, controls, persistence, dynamic speed, and obstacles
4. Complete Phase 4: add tests, perform manual verification, clean up code, and finalize documentation

## 17. Final Note
This file is the operational roadmap for implementation. During development, we should follow this plan in order and avoid skipping directly to advanced features. That is the safest way to build the game successfully and keep the code understandable.
