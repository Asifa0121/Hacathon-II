"""
Main console interface for the Todo App.
Provides the menu loop and user interaction.
"""
import task_manager
from task_manager import TaskManager
import models
from models import Task
from typing import Optional


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*40)
    print("TODO APP - Console Interface")
    print("="*40)
    print("1. Add task")
    print("2. View tasks")
    print("3. Update task")
    print("4. Delete task")
    print("5. Mark complete/incomplete")
    print("6. Exit")
    print("="*40)


def get_user_choice() -> int:
    """
    Get and validate user menu choice.

    Returns:
        Valid menu choice (1-6) or -1 if invalid input
    """
    try:
        choice = int(input("Enter your choice (1-6): ").strip())
        if 1 <= choice <= 6:
            return choice
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
            return -1
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 6.")
        return -1


def add_task_ui(task_manager: TaskManager):
    """Handle the add task user interface."""
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()

    if not title:
        print("Error: Task title cannot be empty.")
        return

    description = input("Enter task description (optional, press Enter to skip): ").strip()
    if not description:  # If empty, use empty string instead of None
        description = ""

    try:
        task = task_manager.add_task(title, description)
        print(f"Task added successfully! ID: {task.id}, Title: {task.title}")
    except ValueError as e:
        print(f"Error: {e}")


def view_tasks_ui(task_manager: TaskManager):
    """Handle the view tasks user interface."""
    print("\n--- Task List ---")
    tasks = task_manager.list_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print(f"{'ID':<4} {'Status':<12} {'Title':<20} {'Description'}")
    print("-" * 60)

    for task in tasks:
        status = "Complete" if task.completed else "Incomplete"
        title = task.title if len(task.title) <= 19 else task.title[:17] + ".."
        description = task.description if len(task.description) <= 20 else task.description[:18] + ".."
        print(f"{task.id:<4} {status:<12} {title:<20} {description}")


def update_task_ui(task_manager: TaskManager):
    """Handle the update task user interface."""
    print("\n--- Update Task ---")

    try:
        task_id = int(input("Enter task ID to update: ").strip())
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        return

    # Check if task exists
    existing_task = task_manager.get_task_by_id(task_id)
    if existing_task is None:
        print(f"Task with ID {task_id} not found.")
        return

    print(f"Current task: ID {existing_task.id}, Title: '{existing_task.title}', Description: '{existing_task.description}'")

    new_title = input(f"Enter new title (current: '{existing_task.title}', press Enter to keep current): ").strip()
    if not new_title:  # If empty, keep current title
        new_title = None
    elif not new_title.strip():  # If only whitespace, set to None to keep current
        new_title = None

    new_description = input(f"Enter new description (current: '{existing_task.description}', press Enter to keep current): ").strip()
    if new_description == "":  # If empty, keep current description
        new_description = None

    try:
        success = task_manager.update_task(task_id, new_title, new_description)
        if success:
            print("Task updated successfully!")
        else:
            print("Failed to update task.")
    except ValueError as e:
        print(f"Error: {e}")


def delete_task_ui(task_manager: TaskManager):
    """Handle the delete task user interface."""
    print("\n--- Delete Task ---")

    try:
        task_id = int(input("Enter task ID to delete: ").strip())
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        return

    success = task_manager.delete_task(task_id)
    if success:
        print(f"Task with ID {task_id} deleted successfully!")
    else:
        print(f"Task with ID {task_id} not found.")


def toggle_task_ui(task_manager: TaskManager):
    """Handle the toggle task completion user interface."""
    print("\n--- Toggle Task Completion ---")

    try:
        task_id = int(input("Enter task ID to toggle: ").strip())
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        return

    success = task_manager.toggle_task_completion(task_id)
    if success:
        task = task_manager.get_task_by_id(task_id)
        status = "complete" if task.completed else "incomplete"
        print(f"Task with ID {task_id} marked as {status}!")
    else:
        print(f"Task with ID {task_id} not found.")


def main():
    """Main application loop."""
    print("Welcome to the Todo App!")
    print("This is a console-based application for managing your tasks.")

    task_manager = TaskManager()

    while True:
        display_menu()
        choice = get_user_choice()

        if choice == -1:
            # Invalid input, continue to next iteration
            continue
        elif choice == 1:
            add_task_ui(task_manager)
        elif choice == 2:
            view_tasks_ui(task_manager)
        elif choice == 3:
            update_task_ui(task_manager)
        elif choice == 4:
            delete_task_ui(task_manager)
        elif choice == 5:
            toggle_task_ui(task_manager)
        elif choice == 6:
            print("\nThank you for using the Todo App. Goodbye!")
            break


if __name__ == "__main__":
    main()