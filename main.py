tasks = []

def add_task():
    task = input("Enter a task: ")
    tasks.append({"task": task, "completed": False})
    print("Task added successfully!")

def main():
    print("===== TO-DO LIST MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Complete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

if __name__ == "__main__":
    main()