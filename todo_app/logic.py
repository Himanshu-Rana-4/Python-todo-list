
"""Contains the business logic for managing tasks."""


class TaskNotFoundError(Exception):
    """Raised when no task matches the requested id or number."""


def next_id(tasks):
    """Return an unused id."""
    return max((task["id"] for task in tasks), default=0) + 1


def add_task(tasks, title):
    """Create a task, append it and return it."""
    title = title.strip()

    if not title:
        raise ValueError("Task title cannot be empty.")

    task = {
        "id": next_id(tasks),
        "title": title,
        "done": False
    }

    tasks.append(task)
    return task


def find_task(tasks, task_id):
    """Find a task by id."""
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
    """Change the title of an existing task."""
    task = find_task(tasks, task_id)
    new_title = new_title.strip()

    if not new_title:
        raise ValueError("Task title cannot be empty.")

    task["title"] = new_title
    return task
