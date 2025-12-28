# Quickstart: Todo App

## Getting Started

1. Ensure Python 3.13+ is installed on your system
2. Clone or download the project
3. Navigate to the project directory
4. Run the application: `python src/main.py`

## Running the Application

```bash
python src/main.py
```

The console application will start and display a menu with the following options:

1. Add task
2. View tasks
3. Update task
4. Delete task
5. Mark complete/incomplete
6. Exit

## Basic Usage

### Adding a Task
1. Select option 1 (Add task)
2. Enter the task title when prompted
3. Optionally enter a description
4. The task will be added with a unique ID and "incomplete" status

### Viewing Tasks
1. Select option 2 (View tasks)
2. All tasks will be displayed with ID, title, description, and completion status

### Updating a Task
1. Select option 3 (Update task)
2. Enter the task ID you want to update
3. Enter the new title (or press Enter to keep current)
4. Enter the new description (or press Enter to keep current)

### Deleting a Task
1. Select option 4 (Delete task)
2. Enter the task ID you want to delete
3. Confirm the deletion

### Marking Complete/Incomplete
1. Select option 5 (Mark complete/incomplete)
2. Enter the task ID
3. The completion status will toggle

## Error Handling

The application handles invalid inputs gracefully:
- Invalid menu selections will prompt for valid input
- Non-existent task IDs will show an error message
- Empty titles will be rejected with an error message
- The application will not crash on invalid input