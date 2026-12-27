tasks = []

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\n===== YOUR TASKS =====")
        for index, task in enumerate(tasks, start=1):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{index}. {task['task']} - {status}")

def main():
    print("===== TO-DO LIST MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Complete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "2":
        view_tasks()

if __name__ == "__main__":
    main()