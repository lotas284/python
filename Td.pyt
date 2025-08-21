
tasks = []

def add_task(task):
    tasks.append(task)
    print(f"Task '{task}' added")

def view_task():
    if not tasks:
        print("No tasks yet!")
    else:
        print("Your Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def delete_task(index):
    if 1<= index <= len(tasks):
        removed_task = tasks.pop(index -1)
        print(f"Task '{removed_task}' deleted!")
    else:
        print("Invalid task number!")

while True:
    print("\nTo-Do List Menu:")
    print("1. Add Task")
    print("2. View Task")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter Choice (1-4):")

    if choice == "1":
        task = input("Enter task:")
        add_task(task)
    elif choice == "2":
        view_task()
    elif choice == "3":
        view_task()
        task_num = int(input("Enter task number to delete:"))
        delete_task(task_num)
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")

