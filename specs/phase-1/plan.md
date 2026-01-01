# Implementation Plan: Phase I - In-Memory Python Console App

## Architecture
We will use a clean, module-based architecture.

### Components
1.  **Domain Model (`models.py`)**: Defines the `Task` data class.
2.  **Service Layer (`todo_service.py`)**: Contains the business logic for managing tasks (CRUD).
3.  **CLI Interface (`main.py`)**: Handles user input/output and loop.

### Data Structures
-   `List[Task]` or `Dict[int, Task]` to store tasks in memory.

### Interfaces
#### Task Data Class
```python
class Task:
    id: int
    title: string
    description: string
    is_completed: bool
```

#### Service Methods
- `add_task(title, description) -> Task`
- `get_all_tasks() -> List[Task]`
- `update_task(id, title, description) -> Task`
- `delete_task(id) -> bool`
- `toggle_complete(id) -> Task`

## Sequence
1.  User enters a command (e.g., "add", "list", "delete").
2.  CLI parses input and calls the corresponding Service method.
3.  Service updates the in-memory state.
4.  CLI displays a confirmation or the updated list.

## Error Handling
- Use custom exceptions or clear return values for "Task not found".
- Validate that titles are not empty.

## Refinement
- We will use `rich` for better console output if available, or stick to standard `print` for simplicity initially.
