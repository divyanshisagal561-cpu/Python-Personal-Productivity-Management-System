import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime 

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

if __name__ == "__main__":

    df = load_tasks()

    # print(df)

def calculate_metrics(df):
    total_tasks = len(df)
    completed_tasks = len(df[df["Status"] == "Completed"])
    pending_tasks = len(df[df["Status"] == "Pending"])

    if total_tasks > 0:
        completion_percentage = (completed_tasks / total_tasks) * 100
    else:
        completion_percentage = 0

    print("\n===== PRODUCTIVITY SUMMARY =====")

    print("Total number of tasks:", total_tasks)
    print("Completed tasks:", completed_tasks)
    print("Pending tasks:", pending_tasks)
    print("Completion percentage:", round(completion_percentage, 2),"%")

def category_analysis(df):
    category_wise = df["Category"].value_counts()

    print("\n===== CATEGORY-WISE TASK ANALYSIS =====")
    print(category_wise)

def priority_analysis(df):
    priority_wise = df["Priority"].value_counts()

    print("\n===== PRIORITY-WISE TASK ANALYSIS =====")
    print(priority_wise)

def overdue_analysis(df):
    today = datetime.now().date()

    df["Due Date"] = pd.to_datetime(
        df["Due Date"],
        format = "%d-%m-%Y",
        errors = "coerce",
    )

    overdue_tasks = df[
        (df["Due Date"].dt.date < today) &
        (df["Status"] == "Pending")
    ]

    if overdue_tasks.empty:
        print("No overdue task is found.")
    else:
        print("\n===== OVERDUE TASKS =====")
        print(overdue_tasks[
            ["Task ID", "Task Name", "Due Date", "Priority", "Status"]
        ])


def productivity_trends(df):
    completed = df[df["Status"] == "Completed"].copy()

    completed["Completion Date"] = pd.to_datetime(
        completed["Completion Date"],
        errors = "coerce",
        format = "%d-%m-%Y"
    )

    completed = completed.dropna(subset=["Completion Date"])

    daily_completed = completed.groupby(
        completed["Completion Date"].dt.date
    ).size()

    print("\n===== DAILY PRODUCTIVITY TRENDS =====")

    if daily_completed.empty:
        print("No completed task records found.")

    else:
        print(daily_completed)


def plot_task_status(df):
    status = df["Status"].value_counts()

    label = status.index
    value = status.values

    plt.figure(figsize = (7, 7))

    plt.pie(
        value,
        labels = label,
        autopct = "%1.1f%%",
        startangle = 90
    )

    plt.title("Completed vs Pending Tasks")
    plt.show()

def bar_task_Category(df):
    category = df["Category"].value_counts()

    plt.figure(figsize = (8, 5))

    plt.bar(
        category.index,
        category.values,
        color = "yellow"
    )

    plt.xlabel("Categories")
    plt.ylabel("Number of Tasks")
    plt.title("Number of Tasks by Category")

    plt.show()

def bar_tasks_priority(df):
    priority_count = df["Priority"].value_counts()

    plt.figure(figsize = (8, 5))

    plt.bar(
        priority_count.index,
        priority_count.values,
        color = "green"
    )

    plt.xlabel("Priority")
    plt.ylabel("Number of Tasks")
    plt.title("Number of Tasks by Priority")

    plt.show()

def daily_task_completion_trend(df):
    completed = df[df["Status"] == "Completed"].copy()

    completed["Completion Date"] = pd.to_datetime(
        completed["Completion Date"],
        errors = "coerce",
        format = "%d-%m-%Y"
    )

    completed = completed.dropna(subset=["Completion Date"])

    daily_completed = completed.groupby(
    completed["Completion Date"].dt.date
    ).size()

    daily_completed = daily_completed.sort_index()

    plt.figure(figsize = (9, 5))

    plt.plot(
        daily_completed.index,
        daily_completed.values,
        marker = "o",
        color = "orange"
    )

    plt.title("Daily Task Completion Trend")
    plt.xlabel("Completion Date")
    plt.ylabel("Number of Completed Tasks")

    plt.show()

def generate_insights(df):
    total_tasks = len(df)
    completed_tasks = len(df[df["Status"] == "Completed"])
    pending_tasks = len(df[df["Status"] == "Pending"])

    if total_tasks > 0:
        completion_percentage = (completed_tasks / total_tasks) * 100
    else:
        completion_percentage = 0

    category_count = df["Category"].value_counts()
    priority_count = df["Priority"].value_counts()

    print("\n===== PRODUCTIVITY SUMMARY =====")

    print("1. Total number of tasks:", total_tasks)
    print("2. Completed tasks:", completed_tasks)
    print("3. Pending tasks:", pending_tasks)
    print("4. Completion percentage:", round(completion_percentage, 2),"%")

    if not category_count.empty:
        print("5. Most Active Category:", category_count.idxmax())
    else:
        print("5. Most Active Category: Not Avaliable.")

    if not priority_count.empty:
        print("6. Most Common Priority:", priority_count.idxmax())
    else:
        print("6. Most Active Priority: Not Avaliable.")

    if completion_percentage >= 75:
        print("7. Great productivity! Most tasks are completed")
    elif completion_percentage >= 40:
        print("7. Good progress! Keep completing your pending tasks.")
    else:
        print("7. You have many pending tasks. Focus on completing them.")

        
if __name__ == "__main__":

    df = load_tasks()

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































