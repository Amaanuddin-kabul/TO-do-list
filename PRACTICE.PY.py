
def show_menu():
    print("\n📌 To-Do List")
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. Mark a task as done ✅")
    print("4. Delete a task ❌")
    print("5. Exit")

def display_tasks(tasks):
    if not tasks:
        print("\n✨ No tasks yet. Take a break!")
    else:
        print("\n📝 Your Tasks:")
        for i, task in enumerate(tasks, start=1):
            status = "✅" if task['done'] else "❌"
            print(f"{i}. {task['title']} [{status}]")

def main():
    tasks = []

    while True:
        show_menu()
        choice = input("\n👉 Choose an option (1-5): ")

        if choice == "1":
            title = input("✍️ Enter your task: ")
            tasks.append({"title": title, "done": False})
            print(f"Task '{title}' added! 🎉")

        elif choice == "2":
            display_tasks(tasks)

        elif choice == "3":
            display_tasks(tasks)
            try:
                task_num = int(input("Enter task number to mark as done: "))
                tasks[task_num-1]['done'] = True
                print("Nice! Task completed ✅")
            except:
                print("⚠️ Invalid choice, try again.")

        elif choice == "4":
            display_tasks(tasks)
            try:
                task_num = int(input("Enter task number to delete: "))
                removed = tasks.pop(task_num-1)
                print(f"Task '{removed['title']}' deleted ❌")
            except:
                print("⚠️ Invalid choice, try again.")

        elif choice == "5":
            print("👋 Goodbye! Stay productive 💪")
            break

        else:
            print("⚠️ Please choose between 1-5.")

if __name__ == "__main__":
    main()
