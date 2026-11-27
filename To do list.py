from asyncio import tasks



todo_list=[]
def menu():
    print("\n----TO DO LIST----")
    print("1.View Task")
    print("2.Add Task")
    print("3.Remove Tasks")
    print("EXIT")
def tasks():
    if not todo_list:
        print("Your to_do List is Empty.")
    else:
        print("\nTasks:")
        for i in enumerate(todo_list,start=1):
            print(f"{i}.{tasks}")
def add_task():
    task=input("Enter the task: ")
    todo_list.append(task)
    print("Task Added!!!!")
def remove_task():
    tasks()
    try:
        task_num=int(input("Enter the Task to remove: "))
        if 1<=task_num<=len(todo_list):
            removed=todo_list.pop(task_num-1)
            print("Removed:{removed}")
        else:
            print("inavalid number")
    except ValueError:
        print("Please enter a valid number")
while True:
    menu()
    choice=input("Choose an option(1-4): ")
    if choice=="1":
        tasks()
    elif choice=="2":
        add_task()
    elif choice=="3":
        remove_task()
    elif choice=="4":
        print("GoodBye.....")
        break
else:
    print("Invalid Choice Please try again.......")