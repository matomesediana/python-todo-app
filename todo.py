tasks = []

while True:
    print("\nTodo app")
    print("1. Add task")
    print("2. View tasks")
    print("3. Exit")

    choice = input("choose option: ")

    if choice == "1":
        task = input("Enter a task:")
        tasks.append(task)
        print("Task added!")
    elif choice == "2":
        print("Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
    elif choice == "3":
        print("goodbye")
        break
    else:
        print("Invalid")