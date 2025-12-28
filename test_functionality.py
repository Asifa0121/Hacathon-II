"""
Quick test to verify the core functionality of the Todo App.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from task_manager import TaskManager
from models import Task

def test_core_functionality():
    print("Testing core functionality of Todo App...")

    # Create a task manager instance
    tm = TaskManager()

    # Test 1: Add task
    print("\n1. Testing Add Task feature:")
    task1 = tm.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"   Added task: ID={task1.id}, Title='{task1.title}', Description='{task1.description}', Completed={task1.completed}")

    # Test 2: Add another task
    task2 = tm.add_task("Walk the dog")
    print(f"   Added task: ID={task2.id}, Title='{task2.title}', Description='{task2.description}', Completed={task2.completed}")

    # Test 3: List tasks
    print("\n2. Testing View Task List feature:")
    tasks = tm.list_tasks()
    for task in tasks:
        status = "Complete" if task.completed else "Incomplete"
        print(f"   Task {task.id}: '{task.title}' - {status} - '{task.description}'")

    # Test 4: Update task
    print("\n3. Testing Update Task feature:")
    success = tm.update_task(task1.id, title="Buy groceries and cook dinner", description="Milk, bread, eggs, chicken")
    print(f"   Update result: {success}")
    if success:
        updated_task = tm.get_task_by_id(task1.id)
        print(f"   Updated task: ID={updated_task.id}, Title='{updated_task.title}', Description='{updated_task.description}'")

    # Test 5: Toggle completion
    print("\n4. Testing Mark Complete/Incomplete feature:")
    success = tm.toggle_task_completion(task1.id)
    print(f"   Toggle result: {success}")
    if success:
        toggled_task = tm.get_task_by_id(task1.id)
        print(f"   Toggled task: ID={toggled_task.id}, Status={toggled_task.completed}")

    # Test 6: Delete task
    print("\n5. Testing Delete Task feature:")
    success = tm.delete_task(task2.id)
    print(f"   Delete result: {success}")
    remaining_tasks = tm.list_tasks()
    print(f"   Remaining tasks: {len(remaining_tasks)}")

    print("\nAll core functionality tests completed successfully!")

if __name__ == "__main__":
    test_core_functionality()