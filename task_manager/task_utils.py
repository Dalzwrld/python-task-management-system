from datetime import datetime
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list
tasks = []


def add_task(title, description, due_date):
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    tasks[index]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(tasks=tasks):
    pending = [t for t in tasks if not t["completed"]]
    for task in pending:
        print(f"Title: {task['title']}, Description: {task['description']}, Due Date: {task['due_date']}")


def calculate_progress(tasks=tasks):
    total = len(tasks)
    if total == 0:
        progress = 0
    else:
        completed = sum(1 for t in tasks if t["completed"])
        progress = (completed / total) * 100
    print(f"Progress: {progress:.2f}%")
    return progress