# Create an empty list to store our tasks
todo_list = []

print("--- WELCOME TO YOUR TO-DO LIST ---")

# Start a loop that keeps running until the user quits
while True:
    print("\nOptions:")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")
    
    choice = input("Choose an option (1-4): ")
    
    if choice == "1":
        # 1. VIEW TASKS
        if not todo_list:
            print("\nYour list is empty!")
        else:
            print("\nYour Tasks:")
            # 'enumerate' automatically numbers the items for us starting at 1
            for index, task in enumerate(todo_list, start=1):
                print(f"{index}. {task}")
                
    elif choice == "2":
        # 2. ADD TASK
        new_task = input("\nEnter the task: ")
        todo_list.append(new_task)
        print(f"'{new_task}' added!")
        
    elif choice == "3":
        # 3. DELETE TASK
        if not todo_list:
            print("\nNothing to delete!")
        else:
            # Show tasks first so the user can pick a number
            print("\nYour Tasks:")
            for index, task in enumerate(todo_list, start=1):
                print(f"{index}. {task}")
                
            number = int(input("\nEnter the number of the task to delete: "))
            # Subtract 1 because Python lists start counting at 0, not 1
            removed = todo_list.pop(number - 1)
            print(f"Removed: '{removed}'")
            
    elif choice == "4":
        # 4. EXIT
        print("\nGoodbye!")
        break
        
    else:
        print("\nInvalid choice. Please pick 1, 2, 3, or 4.")

     