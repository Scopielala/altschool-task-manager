# CLI Task Manager

A command-line application for managing a simple to-do list directly from the terminal, built with Python. This is a practice project completed as part of my backend engineering learning journey at AltSchool Africa.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [How to Run](#how-to-run)
- [Problem Solving Process](#problem-solving-process)
  - [Step 1 — Understand the Problem](#step-1--understand-the-problem)
  - [Step 2 — Design the Solution](#step-2--design-the-solution)
  - [Step 3 — Write the Code](#step-3--write-the-code)
  - [Step 4 — Test and Debug](#step-4--test-and-debug)
- [Concepts Covered](#concepts-covered)
- [Bugs Encountered and Fixed](#bugs-encountered-and-fixed)

---

## Project Overview

This program solves a simple but practical problem:

> *"How do I keep track of tasks I need to do, check their progress, and manage them — all from the terminal?"*

It runs as a continuous loop in the terminal, presenting the user with a menu of options after every action, and only stops when the user explicitly chooses to exit.

---

## Features

- Add a new task by entering a task name
- View all current tasks along with their status (Pending or Done)
- Mark a task as done by selecting it via its ID
- Delete a task from the list by its ID
- Exit the program cleanly
- Handles invalid menu choices and non-existent task IDs gracefully

---

## Project Structure

```
task_manager/
├── model.py     # Defines the Task class (what a task IS and what it can do)
└── main.py      # Runs the program (menu loop, user interaction, program logic)
```

The project intentionally separates the data model from the program logic. This follows the **Single Responsibility Principle** — each file has one clear job. `model.py` is only concerned with what a task looks like. `main.py` is only concerned with running the program.

---

## How to Run

**Requirements:** Python 3.x

**Steps:**

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/altschool-task-manager.git
   ```

2. Navigate into the project folder:
   ```bash
   cd altschool-task-manager
   ```

3. Run the program:
   ```bash
   python main.py
   ```

4. Follow the on-screen menu to manage your tasks.

---

## Problem Solving Process

This project was built by following a structured problem-solving workflow. Each step is documented below.

---

### Step 1 — Understand the Problem

Before writing any code, the goal was to clearly understand what needed to be built.

The program needed to:
- Accept user input from the terminal
- Store tasks somewhere in memory during the session
- Allow the user to perform five actions: add, view, mark as done, delete, and exit
- Keep running until the user decides to stop

Two important structural rules were also identified:
- Tasks must be represented as **objects**, using a `Task` class
- The program must run in a **continuous loop**

A key design question came up at this stage: *if the Task class has `mark_done()` and `__str__()` methods, what about the other actions like add and delete?*

The answer was that **not every action belongs to the Task class**. A task is only responsible for things it does to itself. Adding a task to a list and removing it from a list are the program's responsibility, not the task's. This is the principle of **Single Responsibility**.

---

### Step 2 — Design the Solution

The full logic was planned before any code was written.

**Layer 1 — The Task class:**

```
Task
├── Attributes
│   ├── id      → unique number identifying the task
│   ├── name    → text entered by the user
│   └── status  → "Pending" or "Done"
│
└── Methods
    ├── __init__(id, name)  → creates task, status defaults to "Pending"
    ├── mark_done()         → updates status to "Done"
    └── __str__()           → returns: [1] Buy groceries - Pending
```

**Layer 2 — The main program:**

- A `tasks` list stores all Task objects
- A `task_counter` variable tracks the next ID to assign
- A `while True` loop keeps the program running
- Each menu option maps to a specific action on the list
- An `else` block catches any input outside the valid options

**Edge cases identified at this stage:**
- When marking a task as done or deleting, the user enters an ID. That ID might not exist. A `found` flag was designed to handle this — if the loop finishes without finding the task, a friendly message is shown instead of crashing.

---

### Step 3 — Write the Code

With the design complete, the code was a direct translation of the plan. No guessing — every line traced back to a decision made in Step 2.

**`model.py`:**

```python
class Task:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.status = "Pending"

    def mark_done(self):
        self.status = "Done"

    def __str__(self):
        return f"[{self.id}] {self.name} - {self.status}"
```

**`main.py`:**

```python
from model import Task

def main():
    tasks = []
    task_counter = 1

    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            name = input("Enter task name: ")
            task = Task(task_counter, name)
            tasks.append(task)
            task_counter += 1
            print(f"Task '{name}' added successfully.")

        elif choice == "2":
            if not tasks:
                print("No tasks found.")
            else:
                print("\n--- Your Tasks ---")
                for task in tasks:
                    print(task)

        elif choice == "3":
            task_id = int(input("Enter task ID to mark as done: "))
            found = False
            for task in tasks:
                if task.id == task_id:
                    task.mark_done()
                    found = True
                    print(f"Task [{task_id}] marked as Done.")
                    break
            if not found:
                print(f"No task with ID {task_id} found.")

        elif choice == "4":
            task_id = int(input("Enter task ID to delete: "))
            found = False
            for task in tasks:
                if task.id == task_id:
                    tasks.remove(task)
                    found = True
                    print(f"Task [{task_id}] deleted successfully.")
                    break
            if not found:
                print(f"No task with ID {task_id} found.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

main()
```

---

### Step 4 — Test and Debug

Each menu option was tested manually after the code was written. Two bugs were encountered and resolved:

See the [Bugs Encountered and Fixed](#bugs-encountered-and-fixed) section below for full details.

---

## Concepts Covered

This project was designed to exercise the following Python and software engineering concepts:

**Python Fundamentals:**
- **Variables and Data Types** — storing task names (strings), IDs (integers), and statuses (strings)
- **Data Structures** — using a list to store a collection of Task objects
- **Control Flow** — handling menu choices with `if/elif/else` conditionals
- **Loops** — using `while True` to keep the program running, and `for` loops to search the task list
- **Input and Output** — using `input()` to receive user data and `print()` to display results

**Object-Oriented Programming (OOP):**
- **Classes and Objects** — defining a `Task` class and creating instances from it
- **`__init__`** — the constructor method that initialises a new task with an ID, name, and default status
- **Instance Attributes** — `self.id`, `self.name`, `self.status` store data on each individual task object
- **Instance Methods** — `mark_done()` and `__str__()` define behaviour specific to a task
- **Dunder Methods** — `__init__` and `__str__` are special Python methods recognised by double underscores on both sides
- **Single Responsibility Principle** — the Task class only handles what a task does to itself; the main program handles everything else

**Software Engineering Practices:**
- **Separation of Concerns** — splitting the model and program logic into separate files
- **Problem decomposition** — breaking a program down into layers before writing code
- **Edge case handling** — using a `found` flag to handle cases where a task ID does not exist
- **Git version control** — initialising a repo, making meaningful commits, and pushing to GitHub

---

## Bugs Encountered and Fixed

### Bug 1 — `TypeError: Task() takes no arguments`

**What happened:** When trying to add a task, Python threw a `TypeError` saying the Task class took no arguments.

**Root cause:** The constructor method was typed as `__int__` instead of `__init__`. Since `__int__` is a valid but unrelated Python method (used for integer conversion), Python did not raise a syntax error — it simply never treated it as a constructor. This made the bug difficult to spot.

**Fix:** Corrected the method name to `__init__`.

**Lesson:** Dunder methods must be spelled exactly. A single character off means Python treats it as a regular method and never calls it automatically.

---

### Bug 2 — `<models.Task object at 0x00000200B5948C20>` printed instead of task details

**What happened:** When viewing tasks, the terminal printed a raw memory address instead of the readable task format.

**Root cause:** The `__str__` method had a typo in its name, so Python could not find it. When Python cannot find `__str__`, it falls back to printing the object's memory location by default.

**Fix:** Corrected the method name to `__str__`.

**Lesson:** Same principle as Bug 1 — dunder methods require exact spelling on both sides.

---

### Bug 3 — `AttributeError: 'Task' object has no attribute 'remove'`

**What happened:** When testing the delete option, Python threw an `AttributeError`.

**Root cause:** The delete code called `task.remove(task)` instead of `tasks.remove(task)`. One character difference — `task` (a single object) vs `tasks` (the list). The Task class has no `remove` method because removing a task from a list is the program's responsibility, not the task's.

**Fix:** Changed `task.remove(task)` to `tasks.remove(task)`.

**Lesson:** Python lists have a built-in `remove()` method. Individual objects do not, unless you define one. Always ask — *who is responsible for this action?*

---

*Built by Scopie — AltSchool Africa Backend Engineering*
