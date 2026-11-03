# Hospital Patient Data Analyzer

## Project Overview
The Hospital Patient Data Analyzer is a Python-based console application designed to process, clean, and analyze patient records. It automates the generation of a dummy dataset (`patients.csv`) and utilizes the Pandas and Matplotlib libraries to provide insights into hospital operations, such as department-wise patient loads, average lengths of stay, and age group distributions.

## Objectives
- To demonstrate data manipulation and cleaning using the `pandas` library.
- To handle missing data (e.g., filling missing ages with the median) and remove duplicate records.
- To calculate derived metrics, such as the length of stay in days.
- To categorize data into meaningful groups (e.g., age groups).
- To visualize analyzed data using `matplotlib` bar charts.
- To provide an interactive command-line interface (CLI) for users to execute specific test cases and view results.

## Features
- **Automated Data Generation:** Creates a dummy `patients.csv` file if it doesn't already exist.
- **Data Cleaning:** Automatically detects and removes duplicate rows and fills missing age values with the median age.
- **Data Transformation:** Converts date strings into datetime objects and calculates the length of stay for each patient.
- **Data Categorization:** Bins patients into specific age groups (0-40, 41-60, 61+).
- **Interactive CLI Menu:** Allows users to choose between viewing department counts, length of stay statistics, data cleaning info, or a comprehensive summary with a visualization.
- **Data Visualization:** Generates a bar chart showing the patient load across different hospital departments.

## Requirements
To run this project, you need the following installed on your system:
- Python 3.x
- `pandas` library
- `matplotlib` library

You can install the required libraries using pip:
`pip install pandas matplotlib`

## Execution Instructions
1. **Download the code:** Save the provided Python script as `one.py`.
2. **Open your terminal or command prompt:** Navigate to the directory where you saved `one.py`.
3. **Run the script:** Execute the following command:
   `python one.py`
4. **Interact with the Menu:** Upon execution, the script will automatically create `patients.csv` (if missing) and present a menu. Enter a number between 1 and 5 to execute the corresponding feature/test case.

## Input/Output Details

### Input
- **Dataset:** The application automatically generates a dummy dataset (`patients.csv`) containing the following columns:
  - `Patient_ID`: Unique identifier for the patient.
  - `Age`: Age of the patient (contains intentional missing values for testing).
  - `Gender`: Patient gender (M/F).
  - `Department`: The hospital department (e.g., Cardiology, Ortho, ENT).
  - `Admit_Date`: The date of admission (YYYY-MM-DD format).
  - `Discharge_Date`: The date of discharge (YYYY-MM-DD format).

### Output
The output depends on the menu option selected by the user:

- **Option 1 (Department Count):** Outputs the total number of unique patients and a breakdown of patient counts per department.
- **Option 2 (Length of Stay):** Outputs the length of stay for a specific test case patient (P4) and the average length of stay for all patients.
- **Option 3 (Data Cleaning Info):** Outputs the number of duplicate rows removed and the median age used to fill missing values.
- **Option 4 (Stay, Age Groups & Chart):** Outputs the average length of stay, a breakdown of patient counts by age group, and launches a Matplotlib window displaying a bar chart of the department-wise patient load.
- **Option 5 (Exit):** Terminates the application.

## Submission Checklist
- [x] Python Code File (`one.py`)
- [x] README File (`README.md`)
- [X] Code Execution & Testing (Ensure all test cases 1-4 provide correct outputs on your local machine)
- [X] Screenshots (Capture screenshots of the output for options 1-4, compile them into a PDF, and upload alongside this code)

Project Mentor
MENTORED BY: Mr.Satyaprakash Sethy

GitHub: @SATYAPRAKASHSETHY

Role: Python Mentor/ Technical Guide
