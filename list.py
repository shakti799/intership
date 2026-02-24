todo_list = []

while True:
    print("\n--- TO DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        todo_list.append(task)
        print("Task added!")

    elif choice == "2":
        if len(todo_list) == 0:
            print("No tasks!")
        else:
            for i, task in enumerate(todo_list, start=1):
                print(i, task)

    elif choice == "3":
        num = int(input("Enter task number to remove: "))
        if 0 < num <= len(todo_list):
            todo_list.pop(num-1)
            print("Task removed!")
        else:
            print("Invalid number")

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice")
