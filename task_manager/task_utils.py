
from .validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

tasks = []

def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as error:
        print(error)
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task number!")


def view_pending_tasks(tasks=tasks):
    pending_tasks = [
        task for task in tasks if not task["completed"]
    ]

    if not pending_tasks:
        print("No pending tasks.")
        return

    for index, task in enumerate(pending_tasks, start=1):
        print(f"{index}. {task['title']} - {task['description']} - Due: {task['due_date']}")


def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        progress = 0
    else:
        completed_tasks = sum(
            1 for task in tasks if task["completed"]
        )
        progress = (completed_tasks / len(tasks)) * 100

    return progress
