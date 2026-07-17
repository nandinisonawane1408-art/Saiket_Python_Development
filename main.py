import os

TASK_FILE = "tasks.txt"

# Load tasks from file
def load_tasks():
    tasks = []
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    status, description = line.split("|", 1)
                    tasks.append({
                        "description": description,
                        "completed": status == "1"
                    })
    return tasks

# Save tasks to file
def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        for task in tasks:
            status = "1" if task["completed"] else "0"
            file.write(f"{status}|{task['description']}\n")

# Display tasks
def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.\n")
        return

    print("\n===== YOUR TASKS =====")
    for i, task in enumerate(tasks, start=1):
        mark = "✓" if task["completed"] else "✗"
        print(f"{i}. {task['description']} [{mark}]")
    print()

tasks = load_tasks()

while True:

    print("========== TO-DO LIST ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append({
            "description": task,
            "completed": False
        })
        save_tasks(tasks)
        print("Task added successfully.\n")

    elif choice == "2":
        view_tasks(tasks)

    elif choice == "3":
        view_tasks(tasks)
        try:
            num = int(input("Task number: "))
            tasks[num-1]["completed"] = True
            save_tasks(tasks)
            print("Task marked as completed.\n")
        except:
            print("Invalid task number.\n")

    elif choice == "4":
        view_tasks(tasks)
        try:
            num = int(input("Task number: "))
            tasks.pop(num-1)
            save_tasks(tasks)
            print("Task deleted.\n")
        except:
            print("Invalid task number.\n")

    elif choice == "5":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice.\n")