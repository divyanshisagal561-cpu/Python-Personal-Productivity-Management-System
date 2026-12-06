import csv
from datetime import datetime

def add_task():
    print("\n======= ADD NEW TASK ========")
    
    while True:
        task_name = input("Enter task name: ").strip()

        if task_name != "":
            break
        else:
            print("Task name cannot be empty!")

    categories = ["Study", "Personal", "Work", "Health", "Other"]

    while True:
        category = input("Enter task category (Study/Personal/Work/Health/Other): ").strip().title()

        if category in categories:
            break
        else:
            print("Invalid category. Try again!")

    priorities = ["High", "Medium", "Low"]

    while True:
        priority = input("Enter task priority (High/Medium/Low): ").strip().title()

        if priority in priorities:
            break
        else:
            print("Invalid priority. Try again!")

    while True:
        due_date = input("Enter due date (DD-MM-YYYY): ").strip()

        try:
            datetime.strptime(due_date, "%d-%m-%Y")
            break

        except ValueError:
            print("Invalid date. Please enter DD-MM-YYYY.")

# ****
    max_id = 100

    fieldnames = [
        "Task ID", "Task Name", "Category", "Priority",
        "Due Date", "Status", "Created Date", "Completion Date"
        ]

    try:
        with open("tasks.csv", "a+", newline="") as file:
            file.seek(0)

            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()

            else:
                for row in reader:
                    if row["Task ID"]:
                        max_id = max(max_id, int(row["Task ID"]))

    except PermissionError:
        print("Error: Cannot access tasks.csv.")
        return

    task_id = max_id + 1

# ****
    created_date = datetime.now().strftime("%d-%m-%Y")

    task = {
        "Task ID": task_id,
        "Task Name": task_name,
        "Category": category,
        "Priority": priority,
        "Due Date": due_date,
        "Status": "Pending",
        "Created Date": created_date,
        "Completion Date": ""
    }

    with open("tasks.csv", "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=task.keys())
        writer.writerow(task)

    print("\nTask added successfully!")
    print("Your Task ID is:", task_id)





def view_task():
    print("\n========= VIEW TASKS =========")

    try:
        with open("tasks.csv", "r", newline = "") as file:
            reader = csv.DictReader(file)
            tasks = list(reader)
    except FileNotFoundError:
        print("Error: tasks.csv file not found.")
        return
    except PermissionError:
        print("Error: Cannot access tasks.csv.")
        return

    if len(tasks) == 0:
        print("Not task found!")
        return

    print("-" * 112)

    print(f"{'ID':<6}{'TASK NAME':<25}{'CATEGORY':<15}{'PRIORITY':<12}{'DUE DATE':<15}{'STATUS':<15}")

    print("-" * 112)

    for task in tasks:
        print(f"{task['Task ID']:<6}{task['Task Name']:<25}{task['Category']:<15}{task['Priority']:<12}{task['Due Date']:<15}{task['Status']:<15}")

    print("-" * 112)

    print("Total tasks: ", len(tasks))





def update_task():
    print("\n========= UPDATE A TASK ==========")

    task_id = input("Enter Task ID: ").strip()

    try:
        with open("tasks.csv", "r", newline = "") as file:
            reader = csv.DictReader(file)
            fieldnames = reader.fieldnames
            tasks = list(reader)

    except FileNotFoundError:
        print("Error: tasks.csv file not found.")
        return

    except PermissionError:
        print("Error: Cannot access tasks.csv.")
        return

    found = False

    for task in tasks:
        if task["Task ID"] == task_id:
            found = True

            print("\nTask Found.")

            print("\n1. Update Task Name")
            print("2. Update Task Category")
            print("3. Update Task Priority")
            print("4. Update Due Date")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                new_name = input("\nEnter new task name: ").strip()

                if new_name != "":
                    task["Task Name"] = new_name
                else:
                    print("\nTask name cannot be empty!")
                    return

            elif choice == "2":
                new_category = input("\nEnter new categort (Study/Personal/Work/Health/Other): ").strip().title()

                if new_category in ["Study", "Personal", "Work", "Health", "Other"]:
                    task["Category"] = new_category
                else:
                    print("\nInvalid category!")
                    return

            elif choice == "3":
                new_priority = input("\nEnter new priority (High/Medium/Low): ").strip().title()

                if new_priority in ["High", "Medium", "Low"]:
                    task["Priority"] = new_priority
                else:
                    print("\nInvalid Priority!")
                    return

            elif choice == "4":
                new_due_date = input("Enter new due date (DD-MM-YYYY): ").strip()

                try:
                    datetime.strptime(new_due_date, "%d-%m-%Y")
                    task["Due Date"] = new_due_date
                except ValueError:
                    print("Invalid date!")
                    return

            else:
                print("Invalid Choice.")
                return
            
            break

# ****
    if found:
        with open("tasks.csv", "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames = fieldnames)
            writer.writeheader()
            writer.writerows(tasks)
        print("\nTask updated successfully!")
    else:
        print("Task not found!")





def delete_task():
    print("\n========= DELETE A TASK ===========")

    task_id = input("Enter Task ID to delete: ").strip()

    try:
        with open("tasks.csv", "r", newline = "") as file:
            reader = csv.DictReader(file)
            fieldnames = reader.fieldnames
            tasks = list(reader)

    except FileNotFoundError:
        print("Error: tasks.csv file not found.")
        return
    
    except PermissionError:
        print("Erroe: Cannot excess tasks.csv.")
        return

    found = False

    for task in tasks:
        if task_id == task["Task ID"]:
            found = True

            print("\nTask Found:", task["Task Name"])

            confirm = input("Are you sure you want to delete? (yes/no):").strip().lower()

            if confirm == "yes":
                tasks.remove(task)
                print("Task deleted successfully!")
            else:
                print("Deletion cancelled!")
            break

    if not found:
        print("Task Not Found!")
# ****
    else:
        if confirm == "yes":
            with open("tasks.csv", "w", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(tasks)




def search_task():
    print("\n========= SEARCH A TASK ==========")

    print("1. Search by Task ID")
    print("2. Search by Name")

    choice = input("\nEnter your choice: ")

    try:
        with open("tasks.csv", "r", newline = "") as file:
            reader = csv.DictReader(file)
            tasks = list(reader)

    except FileNotFoundError:
        print("Error: tasks.csv file not found.")
        return
    
    except PermissionError:
        print("Error: Cannot excess tasks.csv.")
        return

    if len(tasks) == 0:
        print("\nNo Tasks Found!")
        return

    found = False

    if choice == "1":
        task_id = input("Enter Task ID: ") 

        for task in tasks:
            if task["Task ID"] == task_id:
                print("\nTask Found.")
                for key, value in task.items():
                    print(f"{key}: {value}")
                found = True
                break

    elif choice == "2":
        task_name = input("Enter task name: ").lower().strip()

        for task in tasks:
            if task_name in task["Task Name"].lower():
                print("\nTask Found.")
                for key, value in task.items():
                    print(f"{key}: {value}")
                found = True

    else:
        print("Invalid Choice. Try again!")
        return

    if found == False:
        print("Task Not Found!")


            

def completed_task():
    print("\n======== MARK TASK AS COMPLETED =========")

    task_id = input("Enter Task ID: ").strip()

    try:
        with open("tasks.csv", "r", newline = "") as file:
            reader = csv.DictReader(file)
            fieldnames = reader.fieldnames
            tasks = list(reader)

    except FileNotFoundError:
        print("Error: tasks.csv file not found.")
        return
    
    except PermissionError:
        print("Erroe: Cannot excess tasks.csv.")
        return

    found = False

    for task in tasks:
        if task_id == task["Task ID"]:
            found = True

            if task["Status"] == "Completed":
                print("Task is already completed!")
                return
                
            task["Status"] = "Completed"

            task["Completion Date"] = datetime.now().strftime("%d-%m-%Y")

            print("Task Marked as Completed Succesfully!")

            print("Completion Date:", task["Completion Date"])
            break

    if found == False:
        print("Task Not Found!")
        return

    with open("tasks.csv", "w", newline = "") as file:
        writer = csv.DictWriter(file, fieldnames = fieldnames)
        writer.writeheader()
        writer.writerows(tasks)











































































































