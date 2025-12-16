tasks = []

def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print(f"Task '{task}' added!")

def view_tasks():
    if not tasks:
        print("No tasks in the list yet.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks,1):
            print(f"{i}. {task}")
        print()

def remove_task():
    view_tasks()
    if tasks:
        try:
            task_num = int(input("Enter the number of the task to remove: "))
            removed = tasks.pop(task_num - 1)
            print(f"Task '{removed}' removed.\n")
        except (ValueError, IndexError):
            print("Invalid task number.\n")

def main():
    while True:
        print("\nTo-Do List")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

main()
