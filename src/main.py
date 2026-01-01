import sys
from service import TodoService

def print_menu():
    print("\n--- TODO LIST (PHASE I) ---")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Toggle Task Completion")
    print("5. Delete Task")
    print("6. Exit")

def main():
    service = TodoService()

    while True:
        print_menu()
        choice = input("Select an option (1-6): ").strip()

        if choice == '1':
            title = input("Enter title: ").strip()
            if not title:
                print("Error: Title is required.")
                continue
            desc = input("Enter description (optional): ").strip()
            task = service.add_task(title, desc)
            print(f"Task added with ID: {task.id}")

        elif choice == '2':
            tasks = service.list_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\nID  | Status    | Title")
                print("-" * 30)
                for t in tasks:
                    status = "[X]" if t.is_completed else "[ ]"
                    print(f"{t.id:<3} | {status:<9} | {t.title}")

        elif choice == '3':
            id_str = input("Enter Task ID to update: ").strip()
            if not id_str.isdigit():
                print("Error: ID must be a number.")
                continue

            task_id = int(id_str)
            title = input("Enter new title (leave blank to keep current): ").strip()
            desc = input("Enter new description (leave blank to keep current): ").strip()

            task = service.update_task(task_id, title if title else None, desc if desc else None)
            if task:
                print("Task updated successfully.")
            else:
                print("Error: Task not found.")

        elif choice == '4':
            id_str = input("Enter Task ID to toggle: ").strip()
            if not id_str.isdigit():
                print("Error: ID must be a number.")
                continue

            task_id = int(id_str)
            task = service.toggle_task(task_id)
            if task:
                status = "completed" if task.is_completed else "pending"
                print(f"Task {task_id} is now {status}.")
            else:
                print("Error: Task not found.")

        elif choice == '5':
            id_str = input("Enter Task ID to delete: ").strip()
            if not id_str.isdigit():
                print("Error: ID must be a number.")
                continue

            task_id = int(id_str)
            if service.delete_task(task_id):
                print("Task deleted successfully.")
            else:
                print("Error: Task not found.")

        elif choice == '6':
            print("Exiting. Goodbye!")
            sys.exit(0)

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
