import os

TASKS_FILE = "tasks.txt"

def load_tasks():
    """Load tasks from the text file."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return [line.strip() for line in f.readlines() if line.strip()]

def save_tasks(tasks):
    """Save all tasks to the text file."""
    with open(TASKS_FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def display_menu():
    """Display the menu options."""
    print("\n===== TO-DO LIST =====")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Delete a task by index")
    print("4. Exit")
    print("======================")

def add_task(tasks):
    """Add a new task."""
    title = input("Enter task title: ").strip()
    if title:
        tasks.append(title)
        save_tasks(tasks)
        print(f"Task '{title}' added successfully!")
    else:
        print("Task title cannot be empty.")

def view_tasks(tasks):
    """Display all tasks with their index numbers."""
    if not tasks:
        print("No tasks found.")
        return
    print("\n----- Your Tasks -----")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
    print("----------------------")

def delete_task(tasks):
    """Delete a task by its index number."""
    view_tasks(tasks)
    if not tasks:
        return
    try:
        index = int(input("Enter the index number of the task to delete: "))
        if 1 <= index <= len(tasks):
            removed = tasks.pop(index - 1)
            save_tasks(tasks)
            print(f"Task '{removed}' deleted successfully!")
        else:
            print(f"Invalid index. Please enter a number between 1 and {len(tasks)}.")
    except ValueError:
        print("Invalid input. Please enter a valid number.")

def main():
    """Main program loop."""
    tasks = load_tasks()
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
