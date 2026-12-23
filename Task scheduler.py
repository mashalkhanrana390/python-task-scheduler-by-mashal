
# Task Scheduler
# Developed by Mashal Khan

tasks = []

def add_task():
    task_name = input("Enter task name: ")
    priority = input("Enter priority (high/medium/low): ")

    tasks.append({
        "name": task_name,
        "priority": priority,
        "status": "pending"
    })

    print("Task added successfully!")


def view_tasks():
    if not tasks:
        print("No tasks found!")
        return

    for i, task in enumerate(tasks, 1):
        print(
            i, task["name"],
            "|", task["priority"],
            "|", task["status"]
        )


def search_task():
    name = input("Enter task name: ")

    for task in tasks:
        if task["name"].lower() == name.lower():
            print("Task found:", task)
            return

    print("Task not found!")


while True:

    print("\n====== TASK SCHEDULER ======")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Search Task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        search_task()

    elif choice == "4":
        print("Thank you for using my Task Scheduler!")
        break

    else:
        print("Invalid choice!")
