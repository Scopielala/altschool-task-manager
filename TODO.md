# Task Manager — Improvement Tracker

This file tracks planned improvements to the CLI Task Manager project.
Each item is organised by level, with a status indicator and notes on what needs to be done.

**Status Key:**
- `[ ]` → Not started
- `[~]` → In progress
- `[x]` → Done

---

## Level 1 — Robustness (fix weak spots in the current code)

- [ ] **Handle non-integer input on options 3 and 4**
  - Currently, typing letters when asked for a task ID crashes the program with a `ValueError`
  - Fix: Wrap `int(input(...))` in a `try/except ValueError` block and print a friendly message instead

- [ ] **Prevent marking an already-done task as done again**
  - Currently, calling mark_done() on a completed task silently does nothing
  - Fix: Add a check inside `mark_done()` — if status is already "Done", inform the user and return early

- [ ] **Prevent adding an empty task name**
  - Currently, pressing Enter without typing anything stores an empty string as a task name
  - Fix: Add an `if not name` check after the input and prompt the user to enter a valid name

---

## Level 2 — Features (extend what the program can do)

- [ ] **Edit a task name**
  - Add a new menu option (e.g. option 6) that lets the user update the name of an existing task
  - User selects task by ID, enters the new name, program updates it

- [ ] **Filter tasks by status**
  - Extend the View Tasks option to let the user choose: All / Pending only / Done only
  - This avoids cluttering the view as the task list grows

- [ ] **Task count summary**
  - After displaying tasks, print a short summary line e.g. `3 tasks total — 1 Done, 2 Pending`
  - Gives the user a quick snapshot without counting manually

---

## Level 3 — Persistence (make data survive after the program closes)

- [ ] **JSON file storage**
  - Save the tasks list to a `tasks.json` file when the user exits
  - Reload tasks from the file when the program starts
  - Create the file automatically if it does not exist yet
  - This uses Python's built-in `json` module — no external libraries needed

- [ ] **SQLite database storage** *(after JSON is done)*
  - Replace JSON storage with a local SQLite database using Python's built-in `sqlite3` module
  - This is closer to real backend engineering and reinforces database thinking from the Expense Tracker project

---

## Level 4 — Architecture (how the code is organised)

- [ ] **Introduce a TaskManager class**
  - Move the `tasks` list and all program logic out of `main()` and into a `TaskManager` class
  - The class exposes methods: `add_task()`, `delete_task()`, `get_all_tasks()`, `mark_task_done()`
  - `main()` becomes a thin entry point that only creates a TaskManager and starts the loop
  - This deepens OOP practice and makes the code easier to extend

- [ ] **Separate storage into its own file**
  - Once persistence is added, move all file/database read-write logic into a `storage.py` file
  - Final structure mirrors the three-layer model from FastAPI:
    ```
    task_manager/
    ├── model.py      → Task class (what a task IS)
    ├── storage.py    → read and write tasks to disk
    ├── main.py       → program loop and user interaction
    └── TODO.md       → this file
    ```

---

## Completed

*Nothing here yet — items will move down as they get done.*

---

*Last updated: first working version complete — all five menu options functional.*
