from datetime import datetime


def validate_task_title(title):
    if not title or not title.strip():
        raise ValueError("Title cannot be empty.")
    if len(title.strip()) < 3:
        raise ValueError("Title must be at least 3 characters long.")
    if len(title.strip()) > 100:
        raise ValueError("Title must be 100 characters or fewer.")


def validate_task_description(description):
    if not description or not description.strip():
        raise ValueError("Description cannot be empty.")
    if len(description.strip()) < 5:
        raise ValueError("Description must be at least 5 characters long.")
    if len(description.strip()) > 500:
        raise ValueError("Description must be 500 characters or fewer.")


def validate_due_date(due_date):
    if not due_date or not due_date.strip():
        raise ValueError("Due date cannot be empty.")
    try:
        parsed_date = datetime.strptime(due_date.strip(), "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD (e.g., 2024-12-31).")
    if parsed_date < datetime.today().date():
        raise ValueError("Due date cannot be in the past. Please enter a future date.")