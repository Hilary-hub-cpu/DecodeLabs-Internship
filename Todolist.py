my_tasks = []

def add_tasks():
    global my_tasks
    tasks = input("Enter your task: ")
    if tasks.strip() == "":
        print("Task cannot be empty.")
    else:
        my_tasks.append(tasks)
        print("Task added successfully!")

def view_tasks():
    if len(my_tasks) == 0:
        print("No tasks yet!")
    else:
        for i, task in enumerate(my_tasks, 1):
            print(f"{i}. {task}")

def main():
    while True:
        print("\n=== TO-DO LIST ===")
        print("1. Add tasks")
        print("2. View tasks")
        print("3. Quit")

        choice = input("Your choice: ")
        if choice == "1":
            add_tasks()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            print("Goodbye")
            break
        else:
            print("Please enter a number between 1 and 3, not a letter.")

def run():                        # ← nouvelle fonction qui gère le restart
    while True:
        main()
        print("\nDo you want to restart?")
        print("1. Yes")
        print("2. No")

        again = input("\nYour choice: ").strip()

        if again == "2":
            print("See you next time! 👋")
            break
        elif again != "1":
            print("Invalid input, restarting by default...")

if __name__ == "__main__":
    run()                         