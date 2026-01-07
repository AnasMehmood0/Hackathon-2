# CLI Interface Contract: Task CRUD Operations

## Command Structure
```
python todo.py [action] [parameters]
```

## Actions and Parameters

### Add Task
**Command**: `python todo.py add "task description"`
**Input**: Task description as string parameter
**Output**:
- Success: "Task added with ID: {id}"
- Error: "Error: {error_message}"

### View Tasks
**Command**: `python todo.py list` or `python todo.py view`
**Input**: No parameters
**Output**:
- Success: Formatted list of all tasks showing ID, description, and completion status
- Error: "No tasks found" if list is empty

### Update Task
**Command**: `python todo.py update [id] "new description"`
**Input**: Task ID (integer) and new description (string)
**Output**:
- Success: "Task {id} updated"
- Error: "Error: {error_message}"

### Delete Task
**Command**: `python todo.py delete [id]`
**Input**: Task ID (integer)
**Output**:
- Success: "Task {id} deleted"
- Error: "Error: {error_message}"

### Toggle Completion
**Command**: `python todo.py toggle [id]`
**Input**: Task ID (integer)
**Output**:
- Success: "Task {id} completion status updated"
- Error: "Error: {error_message}"

## Error Conditions
- Invalid task ID: "Error: Task with ID {id} not found"
- Empty description: "Error: Task description cannot be empty"
- Invalid command format: "Error: Invalid command format"
- Missing parameters: "Error: Missing required parameters"

## Example Usage
```
python todo.py add "Buy groceries"
python todo.py list
python todo.py update 1 "Buy groceries for dinner"
python todo.py toggle 1
python todo.py delete 1
```