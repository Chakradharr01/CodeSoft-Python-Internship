# ==================================
# Smart To-Do List Manager
# CodeSoft Python Internship-Task 1
# ==================================

import json
import os
FILE_NAME="tasks.json"

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,"r") as file:
            return json.load(file)
    return []

def save_tasks(tasks):
    with open(FILE_NAME,"w") as file:
        json.dump(tasks,file,indent=4)

tasks=load_tasks()
while True:
    print("\n"+"="*40)
    print("SMART TO-DO LIST MANAGER")
    print("="*40)
    print("1.Add task")
    print("2.View tasks")
    print("3.Update task")
    print("4.Delete task")
    print("5.Mark task complete")
    print("6.Show statistics")
    print("7.Save and Exit")

    choice=input("\n Enter your choice:")

    if choice=="1":
        task_name=input("Enter task name: ")
        task= {
            "task":task_name,
            "completed":False
        }
        tasks.append(task)
        save_tasks(tasks)
        print("Task added successfully")

    elif choice=="2":
        if not tasks:
            print("No tasks available")
        else:
            print("\nYour Tasks:")
            print("_"*40)

            for index,task in enumerate(tasks,start=1):
                if task["completed"]:
                    status="completed"
                else:
                    status="Pending"
                print(f"{index}.[{status}] {task['task']}")

    elif choice=="3":
        if not tasks:
            print("No tasks available to update")
        else:
            print("\n Your tasks: ")
            
            for index,task in enumerate(tasks,start=1):
                print(f"{index}. {task['task']}")
            try:
                task_number=int(input("Enter task number to update:"))
                if(1<=task_number<=len(tasks)):
                    new_task=input("Enter new task name: ")
                    tasks[task_number-1]["task"]=new_task
                    save_tasks(tasks)
                    print("Task updated successfully")
                else:
                    print("Invalid task number")
            except ValueError:
                print("Please enter a valid number")

    elif choice=="4":
        if not tasks:
            print("No tasks available to delete")
        else:
            print("\nYour Tasks: ")
            for index,task in enumerate(tasks,start=1):
                print(f"{index}. {task['task']}")
            try:
                task_number=int(input("Enter task number to delete: "))
                if(1<=task_number<=len(tasks)):
                    deleted_task=tasks.pop(task_number-1)
                    save_tasks(tasks)
                    print(f"Task '{deleted_task['task']}' deleted successfully")
                else:
                    print("Invalid task number")
            except ValueError:
                print("Please enter a valid number")

    elif choice=='5':
        if not tasks:
            print("No tasks available")
        else:
            print("\nYour tasks: ")
            for index, task in enumerate(tasks,start=1):
                if task["completed"]:
                    status="Completed"
                else:
                    status="Pending"
                print(f"{index}. [{status}] {task['task']}")
            try:
                task_number=int(input("Enter task number to mark complete: "))
                if(1<=task_number<=len(tasks)):
                    tasks[task_number-1]["completed"]=True
                    save_tasks(tasks)
                    print("Task marked as completed")
                else:
                    print("Invalid task number")
            except ValueError:
                print("Please enetr a valid number")

    elif choice=="6":
        total_tasks=len(tasks)
        completed_tasks=0
        for task in tasks:
            if task["completed"]:
                completed_tasks+=1
        pending_tasks=total_tasks-completed_tasks
        print("\nTASK STATISTICS")
        print("_" * 30)
        print(f"Total tasks : {total_tasks}")
        print(f"Completed tasks : {completed_tasks}")
        print(f"Pending tasks : {pending_tasks}")

    elif choice=="7":
        save_tasks(tasks)
        print("Thank you for using Smart To-Do List Manager")
        break