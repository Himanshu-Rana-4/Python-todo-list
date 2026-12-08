"""Command-line to-do app. Tasks are saved in tasks.json."""

import json
import os

TASKS_FILE = "tasks.json"


class TaskNotFoundError(Exception):
    """Raised when no task matches the requested id or number."""


class CorruptTasksFileError(Exception):
    """Raised when the tasks file exists but is not a valid list of tasks."""


# ---------------------------------------------------------------
# Storage: reads and writes the file. No input() or print() here.
# ---------------------------------------------------------------

def load_tasks(path=TASKS_FILE):
    """Return the saved tasks. Empty list if the file is missing or empty."""
    try:
        with open(path, encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        return []

    if not content.strip():
        return []

    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        raise CorruptTasksFileError(f"{path} does not contain valid JSON.")

    if not isinstance(data, list):
        raise CorruptTasksFileError(f"{path} must contain a list of tasks.")
    return data


def backup_corrupt_file(path=TASKS_FILE):
    """Rename a bad tasks file to <name>.bak so its content is not lost."""
    backup_path = path + ".bak"
    os.replace(path, backup_path)
    return backup_path


def save_tasks(tasks, path=TASKS_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


# ---------------------------------------------------------------
# Logic: works on the list of tasks. No input() or print() here.
# Later, an API can call these same functions unchanged.
# ---------------------------------------------------------------

def next_id(tasks):
    """Return an unused id: highest existing id + 1 (1 for an empty list)."""
    return max((task["id"] for task in tasks), default=0) + 1


def add_task(tasks, title):
    """Create a task, append it to the list, and return it."""
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty.")
    task = {"id": next_id(tasks), "title": title, "done": False}
    tasks.append(task)
    return task


def find_task(tasks, task_id):
    """Return the task with this id, or raise TaskNotFoundError."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise TaskNotFoundError(f"No task with id {task_id}.")


def complete_task(tasks, task_id):
    task = find_task(tasks, task_id)
    task["done"] = True
    return task


def delete_task(tasks, task_id):
    task = find_task(tasks, task_id)
    tasks.remove(task)
    return task


def edit_task(tasks, task_id, new_title):
    """Change the title of an existing task and return the task."""
    task = find_task(tasks, task_id)
    new_title = new_title.strip()
    if not new_title:
        raise ValueError("Task title cannot be empty.")
    task["title"] = new_title
    return task




# ---------------------------------------------------------------
# User interface: the only part that uses input() and print().
# ---------------------------------------------------------------

def show_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print("\n--- Your Tasks ---")
    for number, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Pending"
        print(f"{number}. {task['title']} - {status}")


def ask_task_id(tasks, prompt):
    """Ask for a number from the displayed list and return that task's id.

    Raises ValueError if the input is not a number, and
    TaskNotFoundError if the number is outside the list.
    """
    number = int(input(prompt))
    if not 1 <= number <= len(tasks):
        raise TaskNotFoundError(f"Task number {number} does not exist.")
    return tasks[number - 1]["id"]


def handle_add(tasks):
    try:
        task = add_task(tasks, input("Enter task: "))
    except ValueError as error:
        print(error)
        return
    save_tasks(tasks)
    print(f"Added: {task['title']}")


def handle_complete(tasks):
    if not tasks:
        print("No tasks found.")
        return

    show_tasks(tasks)
    try:
        task_id = ask_task_id(tasks, "Enter task number to complete: ")
        task = complete_task(tasks, task_id)
    except ValueError:
        print("Please enter a valid number.")
    except TaskNotFoundError as error:
        print(error)
    else:
        save_tasks(tasks)
        print(f"Completed: {task['title']}")


def handle_delete(tasks):
    if not tasks:
        print("No tasks found.")
        return

    show_tasks(tasks)
    try:
        task_id = ask_task_id(tasks, "Enter task number to delete: ")
        task = delete_task(tasks, task_id)
    except ValueError:
        print("Please enter a valid number.")
    except TaskNotFoundError as error:
        print(error)
    else:
        save_tasks(tasks)
        print(f"Deleted: {task['title']}")


def handle_edit(tasks):
    if not tasks:
        print("No tasks found.")
        return
    show_tasks(tasks)
    try:
        task_id = ask_task_id(tasks, "Enter task number to edit: ")
    except ValueError:
        print("Please enter a valid number.")
        return
    except TaskNotFoundError as error:
        print(error)
        return
    new_title = input("Enter new task title: ")
    try:
        task = edit_task(tasks, task_id, new_title)
    except (ValueError, TaskNotFoundError) as error:
        print(error)
    else:
        save_tasks(tasks)
        print(f"Updated: {task['title']}")



def main():
    try:
        tasks = load_tasks()
    except CorruptTasksFileError as error:
        backup = backup_corrupt_file()
        print(f"Warning: {error} A copy was saved as {backup}. Starting fresh.")
        tasks = []

    while True:
        print("\n===== TO-DO APP =====")
        print("1. Add task")
        print("2. View tasks")
        print("3. Complete task")
        print("4. Delete task")
        print("5. Edit task")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            handle_add(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            handle_complete(tasks)
        elif choice == "4":
            handle_delete(tasks)
        elif choice == "5":
            handle_edit(tasks)
        elif choice == "6":
            print("Your tasks are saved.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
