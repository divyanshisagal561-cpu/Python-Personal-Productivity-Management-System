from task_manager import add_task, view_task, update_task, delete_task, search_task, completed_task
from productivity_analysis import (calculate_metrics, category_analysis, priority_analysis, overdue_analysis, productivity_trends, plot_task_status, bar_task_Category, bar_tasks_priority, daily_task_completion_trend, generate_insights)                                
import pandas as pd

def load_tasks():
    try:
        df = pd.read_csv("tasks.csv")
        return df

    except FileNotFoundError:
        print("Error: tasks.csv file not found.")

    except PermissionError:
        print("Error: Permission denied while accessing tasks.csv.")

    except pd.errors.EmptyDataError:
        print("Error: tasks.csv is empty.")

    return pd.DataFrame()

def productivity_dashboard():
    df = load_tasks()

    if df.empty:
        print("No available tasks for analysis.")
        return
    
    calculate_metrics(df)
    category_analysis(df)
    priority_analysis(df)
    overdue_analysis(df)
    productivity_trends(df)

    plot_task_status(df)
    bar_task_Category(df)
    bar_tasks_priority(df)
    daily_task_completion_trend(df)
    
    generate_insights(df)

while True:
    print("\n====================================================")
    print("PERSONAL PRODUCTIVITY MANAGEMENT")
    print("====================================================")
    print("1. Add Task")
    print("2. View All Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Mark Task as Completed")
    print("7. Productivity Analysis")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "8":
        print("Exiting from program...")

        break

    elif choice == "1":
        add_task()

    elif choice == "2":
        view_task()
        
    elif choice == "3":
        update_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        search_task()

    elif choice == "6":
        completed_task()

    elif choice == "7":
        productivity_dashboard()

    else:
        print("Invalid Choice! Try Again.")
        















































