from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str) or not title.strip():
        print("Error: Title cannot be empty.")
        return False
    if len(title.strip()) > 50:
        print("Error: Title must be 50 characters or fewer.")
        return False
    return True


def validate_task_description(description):
    if not isinstance(description, str) or not description.strip():
        print("Error: Description cannot be empty.")
        return False
    if len(description.strip()) > 200:
        print("Error: Description must be 200 characters or fewer.")
        return False
    return True


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        print("Error: Due date must be in YYYY-MM-DD format.")
        return False
