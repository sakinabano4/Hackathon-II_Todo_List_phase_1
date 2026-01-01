from typing import List, Optional
from models import Task

class TodoService:
    """[Task: T-03] Todo Service for managing tasks in-memory."""

    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Create and add a new task."""
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def list_tasks(self, status: Optional[str] = None) -> List[Task]:
        """List all tasks, optionally filtered by status."""
        if status == "completed":
            return [t for t in self._tasks if t.is_completed]
        if status == "pending":
            return [t for t in self._tasks if not t.is_completed]
        return self._tasks

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Find a task by its ID."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """Update an existing task."""
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return task

    def delete_task(self, task_id: int) -> bool:
        """Remove a task by its ID."""
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        self._tasks.remove(task)
        return True

    def toggle_task(self, task_id: int) -> Optional[Task]:
        """Toggle the completion status of a task."""
        task = self.get_task_by_id(task_id)
        if not task:
            return None
        task.is_completed = not task.is_completed
        return task
