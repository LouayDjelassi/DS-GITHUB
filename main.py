tasks = []

while True:
    print("\n===== PERSONAL TASK MANAGER =====")
    print("1. Add a task")
    print("2. Display tasks")
    print("3. Search for a task")
    print("4. Edit a task")
    print("5. Delete a task")
    print("6. Mark task as completed")
    print("0. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter task title: ")

        if task.strip() == "":
            print("Task can't be empty")
        else:
            tasks.append({"title": task, "completed": False})
            print("Task added successfully")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks found")
        else:
            print(f"\nYour Tasks ({len(tasks)} total):")

            for i, task in enumerate(tasks, start=1):
                status = "Completed" if task["completed"] else "To Do"
                print(f"{i}. {task['title']} - {status}")

    elif choice == "3":
        keyword = input("Enter keyword to search: ")
        found = False

        for i, task in enumerate(tasks, start=1):
            if keyword.lower() in task["title"].lower():
                status = "Completed" if task["completed"] else "To Do"
                print(f"{i}. {task['title']} - {status}")
                found = True

        if not found:
            print("No matching tasks found")

    elif choice == "4":
        if len(tasks) == 0:
            print("No tasks to edit")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task['title']}")

            number = int(input("Enter task number to edit: "))

            if 1 <= number <= len(tasks):
                new_title = input("Enter new task title: ")

                if new_title.strip() == "":
                    print("Task can't be empty")
                else:
                    tasks[number - 1]["title"] = new_title
                    print("Task updated successfully")
            else:
                print("Invalid task number")

    elif choice == "5":
        if len(tasks) == 0:
            print("No tasks to delete")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task['title']}")

            number = int(input("Enter task number to delete: "))

            if 1 <= number <= len(tasks):
                deleted = tasks.pop(number - 1)
                print(f"Task '{deleted['title']}' deleted successfully")
            else:
                print("Invalid task number")

    elif choice == "6":
        if len(tasks) == 0:
            print("No tasks available")
        else:
            for i, task in enumerate(tasks, start=1):
                status = "Completed" if task["completed"] else "To Do"
                print(f"{i}. {task['title']} - {status}")

            number = int(input("Enter task number to mark as completed: "))

            if 1 <= number <= len(tasks):
                tasks[number - 1]["completed"] = True
                print("Task marked as completed")
            else:
                print("Invalid task number")

    elif choice == "0":
        print("Exiting program...")
        break

    else:
        print("Invalid, please try again.")
