
"""Command-line interface for the to-do app."""

from todo_app.storage import (
    load_tasks,
    save_tasks,
    backup_corrupt_file,
    CorruptTasksFileError
)

from todo_app.logic import (
    add_task,
    find_task,
    complete_task,
    delete_task,
    edit_task,
    TaskNotFoundError
)


def show_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print("\n--- Your Tasks ---")

    for number, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Pending"
        print(f"{number}. {task['title']} - {status}")


def ask_task_id(tasks, prompt):
    """Ask for a displayed task number and return its id."""
    number = int(input(prompt))

    if not 1 <= number <= len(tasks):
        raise TaskNotFoundError(
            f"Task number {number} does not exist."
        )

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
        task_id = ask_task_id(
            tasks, "Enter task number to complete: "
        )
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
        task_id = ask_task_id(
            tasks, "Enter task number to delete: "
        )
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
        task_id = ask_task_id(
            tasks, "Enter task number to edit: "
        )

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
        print(
            f"Warning: {error} A copy was saved as "
            f"{backup}. Starting fresh."
        )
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
