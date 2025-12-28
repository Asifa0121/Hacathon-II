"""
Task Manager for the Todo App.
Handles all task-related operations in memory.
"""
from typing import List, Optional
from models import Task


class TaskManager:
    """
    Manages tasks in memory with CRUD operations and status toggling.
    """
    def __init__(self):
        """Initialize the task manager with an empty task list and ID counter."""
        self.tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task with the given title and optional description.

        Args:
            title: Required title of the task
            description: Optional description of the task

        Returns:
            The newly created Task object

        Raises:
            ValueError: If title is empty or whitespace-only
        """
        task = Task(id=self._next_id, title=title, description=description, completed=False)
        self.tasks.append(task)
        self._next_id += 1
        return task

    def list_tasks(self) -> List[Task]:
        """
        Get all tasks in the system.

        Returns:
            List of all Task objects
        """
        return self.tasks.copy()  # Return a copy to prevent external modification

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id: The ID of the task to find

        Returns:
            Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update a task's title and/or description by ID.
        Does not change the completion status.

        Args:
            task_id: ID of the task to update
            title: New title (optional, keeps current if None)
            description: New description (optional, keeps current if None)

        Returns:
            True if task was updated, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        # Update title if provided
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Task title cannot be empty or whitespace-only")
            task.title = title

        # Update description if provided
        if description is not None:
            task.description = description

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        self.tasks.remove(task)
        return True

    def toggle_task_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task by ID.

        Args:
            task_id: ID of the task to toggle

        Returns:
            True if task status was toggled, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.completed = not task.completed
        return True

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            The next available task ID
        """
        return self._next_id