# Student Grade & Attendance Analyzer

A Python command-line project that reads student records from a CSV file, calculates student GPA, identifies low attendance, and generates reports and charts.

## Features

- Reads and validates student data from CSV.
- Calculates average marks percentage and GPA for each student.
- Calculates class-level performance statistics.
- Flags students with attendance below **75%**.
- Exports a student performance CSV and a class summary text report.
- Generates GPA and attendance comparison charts with Matplotlib.

## Tech stack

- Python 3
- Pandas
- Matplotlib
- CSV

## Project structure

```text
student-grade-attendance-analyzer/
├── data/
│   └── students.csv
├── charts/
├── reports/
├── analyzer.py
├── main.py
├── reports.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/student-grade-attendance-analyzer.git
   cd student-grade-attendance-analyzer
   ```

2. (Recommended) Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python main.py
   ```

## CSV format

The sample file is `data/students.csv`. It uses one row per student per subject.

| Column | Meaning |
|---|---|
| `student_id` | Unique student identifier |
| `name` | Student name |
| `subject` | Subject name |
| `marks` | Marks obtained |
| `max_marks` | Maximum possible marks |
| `classes_attended` | Number of classes attended |
| `total_classes` | Total number of classes |

If you add more subjects for a student, keep that student's attendance values consistent on every row.

## GPA and attendance calculations

This project uses a simple **10-point GPA estimate**:

`GPA = average subject percentage / 10`

For each subject:

`Subject percentage = (marks / max_marks) × 100`

Attendance:

`Attendance percentage = (classes_attended / total_classes) × 100`

Students below 75% attendance are flagged as `LOW`. This is a simple project-specific GPA calculation, not an official university grading conversion. Change the formula and threshold in `analyzer.py` if your institution uses a different system.

## Generated outputs

Choose option 4 in the menu to create:

- `reports/student_performance_report.csv`
- `reports/class_summary.txt`
- `charts/gpa_comparison.png`
- `charts/attendance_comparison.png`

The `reports/` and `charts/` folders are included in the repository; generated output files are created when you run the report option.

## Future improvements

- Add a search option for a particular student.
- Support different GPA scales and institution-specific grading rules.
- Add subject-wise performance charts.
- Export reports to PDF or Excel.
- Build a graphical user interface.

## Author

Sayed Mohammad Waqaas

A learning project built to practice Python, Pandas, CSV data handling, and data visualization.
