# Personal Productivity Management System

A Python-based, menu-driven task management application that helps users
organize daily responsibilities and understand their productivity
through summaries, task analysis, and visualizations.

The project combines **CSV-based data storage**, **task management
operations**, and **data analysis using Pandas and Matplotlib**.

## Project Overview

The Personal Productivity Management System allows users to create and
manage tasks from a command-line menu. Each task stores information such
as its name, category, priority, due date, status, creation date, and
completion date.

Along with task management, the project provides a productivity analysis
dashboard that summarizes task progress, identifies overdue tasks,
displays productivity trends, and generates charts.

## Features

### 1. Task Management

-   **Add tasks** with a name, category, priority, and due date.
-   **View all tasks** in a formatted table.
-   **Update task details**, including task name, category, priority,
    and due date.
-   **Delete tasks** after confirmation.
-   **Search tasks** by task ID or task name.
-   **Mark tasks as completed** and record the completion date.

### 2. Input Validation and File Handling

-   Prevents empty task names.
-   Validates task categories and priority values.
-   Validates dates using the `DD-MM-YYYY` format.
-   Handles common CSV loading issues, including missing and empty
    files.
-   Stores task records in a CSV file so they remain available between
    program runs.

### 3. Productivity Analysis

The analysis module uses Pandas to calculate and display: - Total number
of tasks. - Completed and pending task counts. - Task completion
percentage. - Category-wise task distribution. - Priority-wise task
distribution. - Overdue pending tasks. - Daily task completion trends. -
Automatically generated productivity insights.

### 4. Data Visualization

Matplotlib is used to generate: - **Pie chart:** completed versus
pending tasks. - **Bar chart:** number of tasks by category. - **Bar
chart:** number of tasks by priority. - **Line chart:** daily task
completion trend.

## Technologies Used

  Technology   Purpose
  ------------ -----------------------------------------------
  Python 3     Application logic and task management
  CSV          Persistent task data storage
  Pandas       Data loading, analysis, grouping, and metrics
  Matplotlib   Productivity charts
  `datetime`   Date validation and date tracking

## Project Structure

``` text
Personal-Productivity-Management-System/
│
├── main.py
├── task_manager.py
├── productivity_analysis.py
├── tasks.csv
├── testing_report_verified.txt
├── screenshots.png
└── README.md
```

  -----------------------------------------------------------------------
  File                                Description
  ----------------------------------- -----------------------------------
  `main.py`                           Displays the main menu and connects
                                      task-management and analysis
                                      functions.

  `task_manager.py`                   Contains functions to add, view,
                                      update, delete, search, and
                                      complete tasks.

  `productivity_analysis.py`          Calculates productivity metrics,
                                      analyzes task data, and creates
                                      visualizations.

  `tasks.csv`                         Stores task records.

  `testing_report_verified.txt`       Documents the test cases and their
                                      recorded results.

  `screenshots.png`                   Contain screenshots and images.

  `README.md`                         Project documentation.
  -----------------------------------------------------------------------

## Installation and Setup

### Prerequisites

-   Python 3 installed on your system.
-   `pip` available for installing Python packages.

### 1. Clone the repository

``` bash
git clone https://github.com/divyanshisagal561-cpu/Python-Personal-Productivity-Management-System.git
```

### 2. Open the project folder

``` bash
cd Python-Personal-Productivity-Management-System
```

### 3. Install the required libraries

``` bash
pip install pandas matplotlib
```

### 4. Run the application

Make sure `main.py`, `task_manager.py`, `productivity_analysis.py`, and
`tasks.csv` are in the same project folder. Then run:

``` bash
python main.py
```

## How to Use

After running `main.py`, the application displays this menu:

``` text
====================================================
PERSONAL PRODUCTIVITY MANAGEMENT
====================================================
1. Add Task
2. View All Task
3. Update Task
4. Delete Task
5. Search Task
6. Mark Task as Completed
7. Productivity Analysis
8. Exit
```

Enter the number for the operation you want to perform.

-   Choose **1** to create a task.
-   Choose **2** to display saved tasks.
-   Choose **3** to update a task.
-   Choose **4** to delete a task.
-   Choose **5** to search by task ID or name.
-   Choose **6** to mark a task as completed.
-   Choose **7** to view productivity summaries and charts.
-   Choose **8** to exit the application.

## CSV Data Format

The application uses `tasks.csv` as its data file. It contains these
columns:

  Column              Description
  ------------------- --------------------------------------------------
  `Task ID`           Unique identifier assigned to a task
  `Task Name`         Name or description of the task
  `Category`          Study, Personal, Work, Health, or Other
  `Priority`          High, Medium, or Low
  `Due Date`          Task deadline in `DD-MM-YYYY` format
  `Status`            Pending or Completed
  `Created Date`      Date the task was created
  `Completion Date`   Date the task was completed; blank while pending

Keep the CSV file in the same directory as the Python files when running
the application.

## Testing

The project includes `testing_report_verified.txt`, which documents **40
test cases** executed in a controlled test environment.

  Testing summary       Result
  ------------------- --------
  Total test cases          40
  Passed                    40
  Failed                     0
  Blocked / Not run          0

The recorded tests cover application startup and exit, menu validation,
task creation, input validation, viewing, searching, updating, deletion,
task completion, productivity analysis, CSV file handling, and
chart-function execution. Chart functions were
execution-tested; their visual appearance was not certified by the
automated tests.

## Learning Outcomes

Through this project, I practised: - Building a menu-driven Python
application. - Organizing code into multiple modules and reusable
functions. - Reading and writing CSV files. - Validating user input and
handling common file errors. - Using Pandas for data analysis. -
Creating charts with Matplotlib. - Testing application workflows with
controlled inputs. - Maintaining project documentation.

## Author

**Divyanshi Sagal**
BCA (AI AND DS) Student

------------------------------------------------------------------------

If you find this project useful, feel free to explore the code and
suggest improvements. 
