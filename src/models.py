from dataclasses import dataclass

@dataclass
class Task:
    """[Task: T-02] Core Data Model."""
    id: int
    title: str
    description: str = ""
    is_completed: bool = False
