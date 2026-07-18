import json

TASKS_FILE = "tasks.json"


def load_tasks():
    """Load tasks from tasks.json and always return a list."""
    try:
        with open(TASKS_FILE, "r") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

    if isinstance(data, list):
        return data
    if isinstance(data, dict) and isinstance(data.get("tasks"), list):
        return data["tasks"]
    return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump({"tasks": tasks}, f, indent=2)


my_tasks = load_tasks()

print('Welcome to task manager. This program will you allow to create a task manager so you can keep track of all the things you need to do.\n')

print('Would you like to see if you have any taks?')
user_input = input(">> ")

if user_input == "yes":
    print('You have the following tasks:')
    for i, task in enumerate(my_tasks, start=1):
        print(f'{i}. {task}')
else:
    print('Okay, no problem!')
    
# If this is the user's first time using the program, ask them to add tasks
if not my_tasks:
    print('You don\'t have any tasks yet. Would you like to add some?')
    user_input = input(">> ")
    if user_input == "yes":
        print('Please enter your tasks (type "done" when finished):')
        while True:
            task = input(">> ")
            if task == "done":
                break
            my_tasks.append(task)
        save_tasks(my_tasks)
