# ==============================
#      TO-DO LIST APP
# ==============================

tasks = []

while True:

    print("\n========== TO-DO LIST ==========")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        if len(tasks) == 0:
            print("\nNo tasks available!")

        else:
            print("\n----- Your Tasks -----")

            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

    elif choice == 2:

        task = input("Enter a new task: ")
        tasks.append(task)

        print("✅ Task added successfully!")

    elif choice == 3:

        if len(tasks) == 0:
            print("\nNo tasks to remove!")

        else:
            print("\n----- Your Tasks -----")

            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

            number = int(input("Enter task number to remove: "))

            if number >= 1 and number <= len(tasks):
                removed_task = tasks.pop(number - 1)
                print(f" '{removed_task}' removed successfully!")
            else:
                print(" Invalid task number!")

    elif choice == 4:

        print("\nThank you for using the To-Do List App!")
        break

    else:
        print(" Invalid choice! Please try again.")