# Task Manager

A command-line Task Manager application using Python and SQLite.

## Features

- Create, list, update, and delete tasks
- Mark tasks as completed or pending (with completion timestamp)
- Search tasks by title keyword
- Filter tasks by status
- Persistent SQLite database storage

## Requirements

- Python 3.6+

## Installation

No additional packages required. This project uses only Python standard libraries.

## How to Run

```bash
python main.py
```

## Project Structure

```
task_manager/
├── main.py           # CLI interface and menu system
├── database.py       # Database connection and initialization
├── task_model.py     # Task data model
├── task_service.py   # Business logic for task operations
└── db/
    └── tasks.db      # SQLite database file (created automatically)
```

## Usage

```
==============================
       TASK MANAGER
==============================
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Mark Task as Completed / Not Completed
6. Search Tasks by Title
7. Filter Tasks by Status
8. Exit
==============================
```

### Add Task
Enter a title (required) and optional description.

### List Tasks
Displays all tasks with ID, status, title, description, and completion timestamp in aligned columns.

### Update Task
Update the title and/or description of an existing task.

### Delete Task
Remove a task after confirmation.

### Mark Task as Completed / Not Completed
Toggle the status of any task.

### Search Tasks by Title
Find tasks by keyword in the title.

### Filter Tasks by Status
View only pending or completed tasks.

## Example

```
Choose an option (1-8): 1
Enter task title: Buy groceries
Enter description (optional): Milk, eggs, bread
Task created successfully with ID: 1

Choose an option (1-8): 2

-------------------------------------------------------------------------------
ID   Status     Title                     Description                    Completed At        
-------------------------------------------------------------------------------
1    ○ PENDING  Buy groceries             Milk, eggs, bread                                    
-------------------------------------------------------------------------------
```

When a task is marked completed, the completion timestamp is automatically recorded:

```
Choose an option (1-8): 5
Enter task ID to toggle status: 1
Task marked as completed.

Choose an option (1-8): 2

-------------------------------------------------------------------------------
ID   Status     Title                     Description                    Completed At        
-------------------------------------------------------------------------------
1    ✓ DONE     Buy groceries             Milk, eggs, bread                 2026-06-15 18:00:00
-------------------------------------------------------------------------------
```