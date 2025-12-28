# Todo App

A console-based todo application implemented in Python. This application allows users to manage tasks in memory with a simple menu-driven interface.

## Features

- Add new tasks with title and optional description
- View all tasks with ID, title, description, and completion status
- Update existing tasks by ID
- Delete tasks by ID
- Mark tasks as complete/incomplete by ID
- All data stored in memory only (no persistence)

## Requirements

- Python 3.13 or higher

## Installation and Setup

1. Clone or download this repository
2. Navigate to the project directory
3. Ensure Python 3.13+ is installed on your system

## How to Run

Execute the following command from the project root directory:

```bash
python src/main.py
```

## Usage

The application provides a simple menu-driven interface:

1. **Add task**: Create a new task with a required title and optional description
2. **View tasks**: Display all tasks with their ID, status, title, and description
3. **Update task**: Modify a task's title or description by entering its ID
4. **Delete task**: Remove a task from the list by entering its ID
5. **Mark complete/incomplete**: Toggle a task's completion status by entering its ID
6. **Exit**: Close the application

## Data Storage

All tasks are stored in memory only. When the application terminates, all data is lost. This application does not persist data to files or databases.

## Error Handling

The application handles invalid inputs gracefully:
- Invalid menu selections will prompt for valid input
- Non-existent task IDs will show an error message
- Empty titles will be rejected with an error message
- The application will not crash on bad input

## Project Structure

```
src/
├── main.py              # Console interface and menu loop
├── task_manager.py      # Core task management logic
└── models.py            # Task data model definition
README.md                # This file
CLAUDE.md                # Spec-driven workflow documentation
```

## Architecture

- **models.py**: Defines the Task data model with validation
- **task_manager.py**: Implements all task operations with in-memory storage
- **main.py**: Provides the console interface and user interaction# Hacathon-II
