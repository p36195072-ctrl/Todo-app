def add_task():
    task = input("enter your task: ")

    file = open("task.txt" , "a")
    file.write(task + "\n")
    file.close()

    print("task saved")



def view_task():
    file = open("task.txt", "r")
    task = file.readlines()

    for index, task in enumerate(task, start = 1):
        print(f"{index}. {task.strip()}")
    file.close()


while True:
    print("1. add task?")
    print("2. view task?")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_task()

    elif choice == 2:
        view_task()

    elif choice == 3:
        break

    else:
        print("Invalid Input cheak it again")
