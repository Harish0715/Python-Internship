Task_File = "tasks.txt"
def load_task():
    try:
        with open(Task_File,"r") as file:
            return[line.strip() for line in file.readlines()]
    except FileNotFoundError:
        return[]

def save_task(tasks):
    with open(Task_File,"w") as file:
        for task in tasks:
            file.write(task + "\n")
def view_task(tasks):
    if not tasks:
        print("No tasks found")
    else:
        print("\nYour tasks")
        for idx,task in enumerate(tasks,start=1):
            print(f"{idx}.{task}")
def add_task(tasks):
    task = input("Enter the task: ")
    tasks.append(task)
    save_task(tasks)
    print("Task added.")

def remove_task(tasks):
    view_task(tasks)
    try:
        index = int(input("Enter task number to remove: "))-1
        if 0<=index<len(tasks):
            removed = tasks.pop(index)
            save_task(tasks)
            print(f"Removed: {removed}")
        else:
            print("Invalid task number")
    except ValueError:
        print("Please enter a valid number")

def main():
    tasks = load_task()
    while True:
        print("\n TO DO LIST ")
        print("1.View tasks")
        print("2.Add tasks")
        print("3.Remove tasks")
        print("4.Exit")
        choose = input("choose an option(1-4):")

        if choose=='1':
            view_task(tasks)
        elif choose=='2':
            add_task(tasks)
        elif choose=='3':
            remove_task(tasks)
        elif choose=='4':
            print("Thank you for using")
            break
        else:
            print("Invalid Input. Try again.")
if __name__ =="__main__":
    main()


