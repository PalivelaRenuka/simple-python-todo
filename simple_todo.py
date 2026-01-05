# simple_todo.py - Super Simple CLI To-Do List for Beginners
# Features: Add, View, Mark Done, Delete, Save to file
# Run: python simple_todo.py

tasks = []  # Simple list to store tasks
filename = "mytasks.txt"

def load_tasks():
    """Load tasks from file"""
    global tasks
    try:
        with open(filename, 'r') as f:
            tasks = [line.strip() for line in f.readlines()]
    except:
        tasks = []

def save_tasks():
    """Save tasks to file"""
    with open(filename, 'w') as f:
        for task in tasks:
            f.write(task + '\n')

def show_menu():
    print("\n=== TO-DO LIST ===")
    print("1. Add task")
    print("2. View tasks") 
    print("3. Mark done")
    print("4. Delete task")
    print("5. Quit")

def main():
    load_tasks()  # Load existing tasks
    
    while True:
        show_menu()
        choice = input("Choose (1-5): ")
        
        if choice == '1':
            task = input("Enter task: ")
            if task:
                tasks.append(task)
                save_tasks()
                print("✅ Task added!")
        
        elif choice == '2':
            if tasks:
                print("\n📋 Your tasks:")
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")
            else:
                print("📭 No tasks!")
        
        elif choice == '3':
            if tasks:
                print("\nCurrent tasks:")
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")
                try:
                    num = int(input("Task number to mark done: ")) - 1
                    if 0 <= num < len(tasks):
                        print(f"🎉 Done: {tasks.pop(num)}")
                        save_tasks()
                    else:
                        print("❌ Wrong number!")
                except:
                    print("❌ Enter a number!")
        
        elif choice == '4':
            if tasks:
                print("\nCurrent tasks:")
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")
                try:
                    num = int(input("Task number to delete: ")) - 1
                    if 0 <= num < len(tasks):
                        print(f"🗑️ Deleted: {tasks.pop(num)}")
                        save_tasks()
                    else:
                        print("❌ Wrong number!")
                except:
                    print("❌ Enter a number!")
        
        elif choice == '5':
            print("👋 Bye!")
            break
        
        else:
            print("❌ Choose 1-5!")

if __name__ == "__main__":
    main()
