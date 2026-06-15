import sys
from database import init_database
from task_service import (
    create_task, get_all_tasks, update_task, delete_task,
    toggle_status, search_tasks, filter_by_status, get_task_by_id
)


def print_menu():
    print("\n" + "=" * 30)
    print("       TASK MANAGER")
    print("=" * 30)
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed / Not Completed")
    print("6. Search Tasks by Title")
    print("7. Filter Tasks by Status")
    print("8. Exit")
    print("=" * 30)


def display_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.")
        return
    
    print("\n" + "-" * 95)
    print(f"{'ID':<4} {'Status':<10} {'Title':<25} {'Description':<30} {'Completed At':<20}")
    print("-" * 95)
    for task in tasks:
        status_icon = "✓ DONE" if task.status == "completed" else "○ PENDING"
        desc = (task.description or "")[:30]
        completed = task.completed_at if task.completed_at else ""
        print(f"{task.id:<4} {status_icon:<10} {task.title[:25]:<25} {desc:<30} {completed:<20}")
    print("-" * 95)


def add_task():
    title = input("\nEnter task title: ").strip()
    if not title:
        print("Error: Title is required.")
        return
    
    description = input("Enter description (optional): ").strip() or None
    
    try:
        task_id = create_task(title, description)
        print(f"Task created successfully with ID: {task_id}")
    except Exception as e:
        print(f"Error creating task: {e}")


def list_tasks():
    tasks = get_all_tasks()
    display_tasks(tasks)


def update_task_menu():
    try:
        task_id = int(input("\nEnter task ID to update: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return
    
    task = get_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return
    
    print(f"\nCurrent task: {task.title}")
    new_title = input(f"New title (press Enter to keep '{task.title}'): ").strip()
    new_desc = input(f"New description (press Enter to keep current): ").strip()
    
    title = new_title if new_title else None
    desc = new_desc if new_desc else None
    
    if update_task(task_id, title=title, description=desc):
        print("Task updated successfully.")
    else:
        print("Error updating task.")


def delete_task_menu():
    try:
        task_id = int(input("\nEnter task ID to delete: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return
    
    task = get_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return
    
    confirm = input(f"Are you sure you want to delete '{task.title}'? (y/n): ").strip().lower()
    if confirm == 'y':
        if delete_task(task_id):
            print("Task deleted successfully.")
        else:
            print("Error deleting task.")
    else:
        print("Deletion cancelled.")


def toggle_status_menu():
    try:
        task_id = int(input("\nEnter task ID to toggle status: "))
    except ValueError:
        print("Error: Please enter a valid number.")
        return
    
    task = get_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return
    
    if toggle_status(task_id):
        new_status = "completed" if task.status == "pending" else "pending"
        print(f"Task marked as {new_status}.")
    else:
        print("Error updating task status.")


def search_tasks_menu():
    keyword = input("\nEnter search keyword: ").strip()
    if not keyword:
        print("Error: Please enter a search keyword.")
        return
    
    tasks = search_tasks(keyword)
    print(f"\nSearch results for '{keyword}':")
    display_tasks(tasks)


def filter_tasks_menu():
    print("\nFilter by status:")
    print("1. Pending")
    print("2. Completed")
    
    choice = input("Choose (1-2): ").strip()
    if choice == "1":
        status = "pending"
    elif choice == "2":
        status = "completed"
    else:
        print("Invalid choice.")
        return
    
    tasks = filter_by_status(status)
    print(f"\n{status.upper()} tasks:")
    display_tasks(tasks)


def main():
    init_database()
    
    while True:
        print_menu()
        choice = input("\nChoose an option (1-8): ").strip()
        
        if choice == "1":
            add_task()
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            update_task_menu()
        elif choice == "4":
            delete_task_menu()
        elif choice == "5":
            toggle_status_menu()
        elif choice == "6":
            search_tasks_menu()
        elif choice == "7":
            filter_tasks_menu()
        elif choice == "8":
            print("\nGoodbye!")
            sys.exit(0)
        else:
            print("Invalid option. Please choose 1-8.")


if __name__ == "__main__":
    main()