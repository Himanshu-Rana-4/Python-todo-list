
"""Handles reading and writing tasks to JSON."""

import json
import os

TASKS_FILE = "tasks.json"


class CorruptTasksFileError(Exception):
    """Raised when the tasks file is not a valid list of tasks."""


def load_tasks(path=TASKS_FILE):
    """Return saved tasks. Empty list if file is missing or empty."""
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
        raise CorruptTasksFileError(
            f"{path} does not contain valid JSON."
        )

    if not isinstance(data, list):
        raise CorruptTasksFileError(
            f"{path} must contain a list of tasks."
        )

    return data


def backup_corrupt_file(path=TASKS_FILE):
    """Rename a corrupt file to .bak."""
    backup_path = path + ".bak"
    os.replace(path, backup_path)
    return backup_path


def save_tasks(tasks, path=TASKS_FILE):
    """Save tasks to JSON."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)
