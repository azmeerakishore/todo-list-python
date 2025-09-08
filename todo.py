# Simple To-Do List Program

tasks = []

def show_menu():
    print("\n📌 To-Do List Menu:")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

def view_tasks():
    if len(tasks) == 0:
        print("\n✅ No tasks in your list.")
    else:
        print("\n📝 Your Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def add_task():
    task = input("\nEnter a new task: ")
    tasks.append(task)
    print(f"✅ Task '{task}' added!")

def remove_task():
    view_tasks()
    if len(tasks) > 0:
        try:
            task_num = int(input("\nEnter task number to remove: "))
            removed = tasks.pop(task_num - 1)
            print(f"❌ Task '{removed}' removed!")
        except (ValueError, IndexError):
            print("⚠️ Invalid task number.")

# Main Program
while True:
    show_menu()
    choice = input("\nEnter your choice (1-4): ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        print("\n👋 Exiting To-Do List. Have a productive day!")
        break
    else:
        print("⚠️ Invalid choice. Try again.")

