import json
import os

FILE = "tasks.json"

# ── File IO functions ──────────────────────────────────────────────────────
def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

# ── Task logic functions ───────────────────────────────────────────────────
def add_task(tasks):
    name = input("Task name: ").strip()
    due = input("Due date (optional, press Enter to skip): ").strip()
    task = {"name": name, "done": False, "due": due if due else None}
    tasks.append(task)
    save_tasks(tasks)
    print("Task added!")

def view_tasks(tasks):
    if not tasks:
        print("No tasks yet!")
        return
    print("\n--- To-Do List ---")
    for i, task in enumerate(tasks, 1):
        status = "✓" if task["done"] else "✗"
        due = f" | Due: {task['due']}" if task["due"] else ""
        print(f"{i}. [{status}] {task['name']}{due}")

def mark_done(tasks):
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to mark done: "))
        tasks[num - 1]["done"] = True
        save_tasks(tasks)
        print("Task marked as done!")
    except (ValueError, IndexError):
        print("Invalid number!")

def delete_task(tasks):
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to delete: "))
        removed = tasks.pop(num - 1)
        save_tasks(tasks)
        print(f"Deleted: {removed['name']}")
    except (ValueError, IndexError):
        print("Invalid number!")

# ── Main menu ──────────────────────────────────────────────────────────────
tasks = load_tasks()

while True:
    print("\n1. Add  2. View  3. Mark Done  4. Delete  5. Exit")
    choice = input("Choose: ").strip()

    if choice == '1':
        add_task(tasks)
    elif choice == '2':
        view_tasks(tasks)
    elif choice == '3':
        mark_done(tasks)
    elif choice == '4':
        delete_task(tasks)
    elif choice == '5':
        print("Goodbye!")
        break
    else:
        print("Invalid option!")