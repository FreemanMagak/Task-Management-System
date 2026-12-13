
# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    if not (
        validate_task_title(title)
        and validate_task_description(description)
        and validate_due_date(due_date)
    ):
        print("Task was not added")
        return None
    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }
    tasks.append(task)
    print("Task added successfully!")
    return task


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(index, int) or not 1 <= index <= len(tasks):
        print("Error: Invalid task number.")
        return False

    task = tasks[index - 1]
    if task["completed"]:
        print("Task is already complete.")
        return False

    task["completed"] = True
    print("Task marked as complete!")
    return True


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [
        (number, task)
        for number, task in enumerate(tasks, start=1)
        if not task["completed"]
    ]

    if not pending:
        print("No pending tasks.")
        return

    print("\nPending Tasks:")
    for number, task in pending:
        print(f"{number}. {task['title']} - {task['description']}"
              f" (Due: {task['due_date']})")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if not tasks:
        return 0.0

    completed = sum(1 for task in tasks if task["completed"])
    progress = (completed / len(tasks)) * 100
    return progress
