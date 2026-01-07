# Quickstart Guide: Todo Application

## Prerequisites
- Python 3.13+ installed
- Command line access

## Installation
No installation required. The application runs directly from source.

## Running the Application

### Command Line Interface
```bash
# Add a new task
python src/main.py add "Task description here"

# View all tasks
python src/main.py list

# Update a task
python src/main.py update 1 "Updated task description"

# Delete a task
python src/main.py delete 1

# Toggle task completion
python src/main.py toggle 1
```

### Interactive Menu (Alternative)
If implemented, run:
```bash
python src/main.py
```
This will launch an interactive menu system.

## Example Workflow
1. Add tasks:
   ```bash
   python src/main.py add "Complete project proposal"
   python src/main.py add "Schedule team meeting"
   ```

2. View tasks:
   ```bash
   python src/main.py list
   ```

3. Update or modify tasks:
   ```bash
   python src/main.py update 1 "Complete project proposal - URGENT"
   ```

4. Mark tasks as complete:
   ```bash
   python src/main.py toggle 1
   ```

5. Remove completed tasks:
   ```bash
   python src/main.py delete 1
   ```

## Expected Output
- Successful operations will return confirmation messages
- Error conditions will return descriptive error messages
- Task lists will display ID, description, and completion status

## Troubleshooting
- Ensure Python 3.13+ is installed and accessible
- Verify correct command syntax
- Check that required parameters are provided for each operation