tasks = []

def show_menu():
    print("\n===== TO-DO LIST MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Complete Task")
    print("5. Exit")

def view_tasks():
    if not tasks:
        print("\nNo tasks available.")
    else:
        print("\n===== YOUR TASKS =====")
        for index, task in enumerate(tasks, start=1):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{index}. {task['task']} - {status}")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "99":
            view_tasks()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Feature not available yet.")

if __name__ == "__main__":
    main()