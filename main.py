from models import Task

def main():

    tasks = []
    task_counter = 1

    while True:
        print("\n----- Task Manager ----")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            name = input("Enter task name: ")
            task = Task(task_counter, name)
            tasks.append(task)
            task_counter += 1
            print(f"Task '{name}' added successfully. ")

        elif choice == "2":
            if not tasks:
                print("No tasks found.")
            else:
                print("\n--- Your Tasks ---")
                for task in tasks:
                    print(task)

        elif choice == "3":
            task_id = int(input("Enter task ID to mark as done: "))
            found = False
            for task in tasks:
                if task.id == task_id:
                    task.mark_done()
                    found = True
                    print(f"Task [{task_id}] marked as Done.")
                    break
            if not found:
                print(f"No task with ID {task_id} found.")

        elif choice == "4":
            task_id = int(input("Enter task ID to delete: "))
            found = False
            for task in tasks:
                if task.id == task_id:
                    tasks.remove(task)
                    found = True
                    print(f"Task [{task_id}] deleted successfuly.")
            if not found:
                print(f"No task with ID {task_id} found.")

        elif choice == "5":
            print("Exiting")
            break

        else:
            print("Invalid choice. pPlease enter a number between 1 and 5.")




main()