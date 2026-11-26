tasks = []

while True:
    print("\n===== TASK MANAGER =====")
    print("1. Add a task")
    print("2. Display tasks")
    print("3. Search for a task")
    print("0. Exit")

    choice = input("Choose an option : ")

    if choice == "1":
        task = input("Enter task title : ")

        if task.strip() == "":
            print("Task can't be empty")
        else:
            tasks.append(task)
            print("Task added successfully")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks found ")
        else:
            print(f"\nYour Tasks ({len(tasks)} total):")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == "3":
        keyword = input("Enter keyword to search: ")
        found = False

        for i, task in enumerate(tasks, start=1):
            if keyword.lower() in task.lower():
                print(f"{i}. {task}")
                found = True

        if not found:
            print("No matching tasks found ")

    elif choice == "0":
        print("Exiting program...")
        break

    else:
        print("Invalid ,Please try again.")
