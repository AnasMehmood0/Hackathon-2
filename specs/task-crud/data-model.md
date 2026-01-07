# Data Model: Task CRUD Operations

## Task Entity

**Definition**: The Task entity represents a single todo item in the application.

**Attributes**:
- `id`: Unique identifier for the task (integer)
  - Auto-generated using sequential numbering
  - Required, immutable once created
- `description`: Text description of the task (string)
  - Required, minimum 1 character
  - Mutable through update operations
- `completed`: Boolean indicating completion status (boolean)
  - Default value: false
  - Mutable through toggle operations

## In-Memory Storage Structure

**Tasks List**: A Python list that stores all Task objects in memory.
- Type: `List[Task]`
- Purpose: Maintains all tasks in memory during application runtime
- Access: Through TaskService methods

**ID Tracking**: A simple counter for generating unique IDs.
- Type: `int`
- Purpose: Ensures each new task gets a unique sequential ID
- Initial value: 1 (or next available ID)

## Data Validation Rules

**Task Creation**:
- Description must not be empty or contain only whitespace
- ID must be unique within the current session
- Completed status defaults to false

**Task Update**:
- Task must exist (valid ID)
- Description must not be empty or contain only whitespace
- ID remains unchanged
- Other attributes may be modified

**Task Deletion**:
- Task must exist (valid ID)
- Task is removed from the in-memory list
- No effect on other tasks

**Task Toggle**:
- Task must exist (valid ID)
- Completed status is flipped (true ↔ false)
- No effect on other attributes

## State Transitions

**Task Lifecycle**:
```
[New Task] --(Create)--> [Incomplete Task] --(Toggle)--> [Complete Task]
                                    |                      |
                                    +--(Toggle)--> [Incomplete Task]
```

- New tasks start with `completed = false`
- Toggle operation switches between `completed = true` and `completed = false`
- Update operation preserves the completion status
- Delete operation removes the task entirely