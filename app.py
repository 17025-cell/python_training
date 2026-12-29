def add_task(tasks):
    task = input("Enter a new task: ").strip()

    if task:
        tasks.append(task)
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")


def view_tasks(tasks):
    if not tasks:
        print("Your task list is empty,")
        return


    print("\nYour Tasks:")

    for number, task in enumerate(tasks, start=1):
        print(f"{number}, {task}")


def main():
    tasks = []

    while True:
        print("\n====================================")
        print("     PYTHON TASK MANAGER")
        print("=====================================")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
                add_task(tasks)

        elif choice == "2":
                view_tasks(tasks)

        elif choice == "3":
                print("Goodbye!")
                break

        else:
                print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
