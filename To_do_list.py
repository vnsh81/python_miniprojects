def task():
    task_list = []
    print("---- WELCOME TO THE TASK MANAGEMENT APP ----")

    try:
        total_task = int(input("Enter how many tasks you want to add: "))
    except ValueError:
        print("Invalid number! Starting with 0 tasks.")
        total_task = 0

    for i in range(1, total_task + 1):
        task_name = input(f"Enter task {i}: ")
        task_list.append(task_name)

    print(f"\nToday's tasks: {task_list}")

    while True:
        print("\nSelect an operation:")
        print("1 - Add Task")
        print("2 - Update Task")
        print("3 - Delete Task")
        print("4 - View Tasks")
        print("5 - Exit")
        
        try:
            operation = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number (1-5).")
            continue

        if operation == 1:
            new_task = input("Enter the task you want to add: ")
            task_list.append(new_task)
            print(f"Task '{new_task}' has been successfully added.")

        elif operation == 2:
            old_task = input("Enter the task you want to update: ")
            if old_task in task_list:
                new_task = input("Enter the new task: ")
                index = task_list.index(old_task)
                task_list[index] = new_task
                print(f"Task '{old_task}' updated to '{new_task}'.")
            else:
                print(f"Task '{old_task}' not found.")

        elif operation == 3:
            del_task = input("Enter the task you want to delete: ")
            if del_task in task_list:
                task_list.remove(del_task)
                print(f"Task '{del_task}' has been deleted.")
            else:
                print(f"Task '{del_task}' not found.")

        elif operation == 4:
            if task_list:
                print("Current tasks:")
                for idx, t in enumerate(task_list, 1):
                    print(f"{idx}. {t}")
            else:
                print("No tasks available.")

        elif operation == 5:
            print("Exiting the Task Management App. Goodbye!")
            break
        else:
            print("Invalid input. Please choose a number between 1 and 5.")

task()

