# Todo In-Memory Python Console App

A simple console-based Todo application with in-memory storage, built in Python.

## Features

- Add new tasks
- View all tasks
- Update task descriptions
- Delete tasks
- Toggle task completion status

## Installation

No installation required. The application runs directly from source with Python 3.13+.

## Usage

```bash
# Add a new task
python src/main.py add "Buy groceries"

# View all tasks
python src/main.py list
# or
python src/main.py view

# Update a task
python src/main.py update 1 "Buy groceries for dinner"

# Delete a task
python src/main.py delete 1

# Toggle task completion
python src/main.py toggle 1
```

## Examples

```bash
# Add tasks
python src/main.py add "Complete project proposal"
python src/main.py add "Schedule team meeting"

# View tasks
python src/main.py list

# Update a task
python src/main.py update 1 "Complete project proposal - URGENT"

# Mark task as complete
python src/main.py toggle 1

# Remove a completed task
python src/main.py delete 1
```

## Architecture

The application follows a layered architecture:

- `src/models/task.py` - Task data model and in-memory storage
- `src/services/task_service.py` - Business logic for task operations
- `src/cli/menu.py` - CLI interface and command handlers
- `src/main.py` - Main application entry point

## Testing

Run the unit tests:
```bash
python -m unittest discover tests/unit
```

Run the integration tests:
```bash
python -m unittest discover tests/integration
```

Run all tests:
```bash
python -m unittest discover tests
```# Hackathon-2
