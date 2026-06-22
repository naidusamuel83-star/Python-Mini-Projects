tasks = []


def menu():
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Complete")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Search Task")
    print("7. Task Counter")
    print("8. Exit")


# ADD TASK
def add_task():
    task_name = input("Enter task: ")
    category = input("Enter category: ")
    priority = input("Enter priority (High/Medium/Low): ")
    deadline = input("Enter deadline (YYYY-MM-DD): ")

    task = {
        "task": task_name,
        "category": category,
        "priority": priority,
        "deadline": deadline,
        "status": False
    }

    tasks.append(task)
    print("Task added successfully!")


# VIEW TASKS
def view_tasks():
    if not tasks:
        print("No tasks found.")
    else:
        print("\n===== YOUR TASKS =====")

        for index, task in enumerate(tasks):
            status = "✔ Completed" if task["status"] else "✘ Pending"

            print(f"""
Task No: {index}
Task: {task['task']}
Category: {task['category']}
Priority: {task['priority']}
Deadline: {task['deadline']}
Status: {status}
-----------------------------
""")


# MARK TASK COMPLETE
def mark_complete():
    view_tasks()

    try:
        index = int(input("Enter task number to mark complete: "))

        if 0 <= index < len(tasks):
            tasks[index]["status"] = True
            print("Task marked as completed!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# UPDATE TASK
def update_task():
    view_tasks()

    try:
        index = int(input("Enter task number to update: "))

        if 0 <= index < len(tasks):

            tasks[index]["task"] = input("Enter new task: ")
            tasks[index]["category"] = input("Enter new category: ")
            tasks[index]["priority"] = input("Enter new priority: ")
            tasks[index]["deadline"] = input("Enter new deadline: ")

            print("Task updated successfully!")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# DELETE TASK
def delete_task():
    view_tasks()

    try:
        index = int(input("Enter task number to delete: "))

        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print(f"Deleted task: {removed['task']}")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# SEARCH TASK
def search_task():
    keyword = input("Enter keyword to search: ").lower()

    found = False

    for index, task in enumerate(tasks):
        if keyword in task["task"].lower():

            status = "✔ Completed" if task["status"] else "✘ Pending"

            print(f"""
Task No: {index}
Task: {task['task']}
Category: {task['category']}
Priority: {task['priority']}
Deadline: {task['deadline']}
Status: {status}
-----------------------------
""")
            found = True

    if not found:
        print("No matching tasks found.")


# TASK COUNTER
def task_counter():
    total = len(tasks)

    completed = 0

    for task in tasks:
        if task["status"]:
            completed += 1

    pending = total - completed

    print(f"""
Total Tasks: {total}
Completed Tasks: {completed}
Pending Tasks: {pending}
""")


# MAIN PROGRAM
while True:
    menu()

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        mark_complete()

    elif choice == "4":
        update_task()

    elif choice == "5":
        delete_task()

    elif choice == "6":
        search_task()

    elif choice == "7":
        task_counter()

    elif choice == "8":
        print("Exiting To-Do List App...")
        break

    else:
        print("Invalid choice. Please try again.")