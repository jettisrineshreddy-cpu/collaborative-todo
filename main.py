tasks = []

def show_menu():
    print("\n===== TO-DO LIST MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Complete Task")
    print("5. Exit")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            print("Add feature coming soon")
        elif choice == "2":
            print("View feature coming soon")
        elif choice == "3":
            print("Delete feature coming soon")
        elif choice == "4":
            print("Complete feature coming soon")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
