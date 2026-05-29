To-Do App

A beginner-friendly Python project that demonstrates how to build a simple file-based To-Do application using functions, loops, and file handling.

📌 Description

This program allows the user to:

Add tasks to a file
View saved tasks with numbering
Exit the program

Tasks are stored permanently in a file named task.txt.

🧠 Concepts Used

Functions
File Handling
Append Mode ('a')
Read Mode ('r')
readlines() method
enumerate() function
for loop
while True loop
if-elif-else
User Input

💻 Code

def add_task():
    task = input("enter your task: ")

    file = open("task.txt", "a")
    file.write(task + "\n")
    file.close()

    print("task saved")

def view_task():
    file = open("task.txt", "r")
    task = file.readlines()

    for index, task in enumerate(task, start=1):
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
        print("Invalid Input check it again")

▶️ Example Output

1. add task?
2. view task?
3. Exit

Enter your choice: 1
enter your task: Learn Python
task saved
Enter your choice: 2
1. Learn Python
2. 
