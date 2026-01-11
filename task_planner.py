import time
import json

FILENAME = "tasks.json"

def load_tasks():
    try:
        with open(FILENAME, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
#import tkinter as tk
#root = tk.Tk()
#root.title("Task Planner")
#root.geometry("500x400")

print("Welcome to the Task Planner!")

task_list = []


def task_add(task): # Function to add a task to the task list
    input_task = input("Enter a task to add to list: ")
    task_list.append(input_task)
    print(f"Task '{input_task}' added to the list.")
    with open(FILENAME, 'w') as file:
        json.dump(task_list, file)
    time.sleep(0.5)
    
def task_view(task): # Function to view all tasks in the task list
    print("Here are your current tasks:")
    task_list = load_tasks()
    i = 1
    for task in task_list:
        print(f"{i}. {task}")
        i += 1
        time.sleep(0.25)

def task_remove(task): # Function to remove a task from the task list
    task_view(task)
    remove_task = input("Enter the task you want to remove: ")
    if remove_task in task_list:
        task_list.remove(remove_task)
        print(f"Task '{remove_task}' removed from the list.")
        time.sleep(0.5)
    else:
        print(f"Task '{remove_task}' not found in the list.")
        time.sleep(0.5)

while True:
    print("What would you like to do?")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Exit")
    user_choice = int(input("Enter your choice (1-4): "))
    if user_choice == 1:
        task_add(task_list)
    elif user_choice == 2:
        task_view(task_list)
    elif user_choice == 3:
        task_remove(task_list)  
    elif user_choice == 4:
        print("Exiting the Task Planner. Goodbye!")
        break