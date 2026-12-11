"""Command-line interface for the Student Grade & Attendance Analyzer."""
from pathlib import Path
from analyzer import load_student_data, build_student_summary, class_summary
from reports import save_report, create_charts

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "students.csv"
REPORT_DIR = BASE_DIR / "reports"
CHART_DIR = BASE_DIR / "charts"

def show_students(summary):
    print("\nSTUDENT PERFORMANCE")
    print("-" * 86)
    print(f"{'ID':<8}{'Name':<22}{'Avg %':>9}{'GPA':>9}{'Attendance':>15}{'Status':>13}")
    print("-" * 86)
    for _, row in summary.iterrows():
        status = "LOW" if row["attendance_percent"] < 75 else "OK"
        print(f"{row['student_id']:<8}{row['name']:<22}"
              f"{row['average_percentage']:>8.1f}%{row['gpa']:>8.2f}"
              f"{row['attendance_percent']:>13.1f}%{status:>13}")

def main():
    print("\n==========================================")
    print("   STUDENT GRADE & ATTENDANCE ANALYZER")
    print("==========================================")
    try:
        data = load_student_data(DATA_FILE)
        summary = build_student_summary(data)
    except (FileNotFoundError, ValueError, KeyError) as error:
        print(f"\nCould not load student data: {error}")
        return

    while True:
        print("\n1. View student performance")
        print("2. View class summary")
        print("3. Show low-attendance students")
        print("4. Generate report and charts")
        print("5. Exit")
        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            show_students(summary)
        elif choice == "2":
            stats = class_summary(summary)
            print("\nCLASS SUMMARY")
            print("-" * 35)
            print(f"Students: {stats['student_count']}")
            print(f"Class average: {stats['class_average']:.2f}%")
            print(f"Average GPA: {stats['average_gpa']:.2f}/10")
            print(f"Average attendance: {stats['average_attendance']:.2f}%")
            print(f"Low-attendance students: {stats['low_attendance_count']}")
        elif choice == "3":
            low = summary[summary["attendance_percent"] < 75]
            if low.empty:
                print("\nNo students are below the 75% attendance threshold.")
            else:
                print("\nStudents below 75% attendance:")
                for _, row in low.iterrows():
                    print(f"- {row['name']} ({row['student_id']}): "
                          f"{row['attendance_percent']:.1f}%")
        elif choice == "4":
            REPORT_DIR.mkdir(exist_ok=True)
            CHART_DIR.mkdir(exist_ok=True)
            report_path = save_report(summary, class_summary(summary), REPORT_DIR)
            chart_paths = create_charts(summary, CHART_DIR)
            print(f"\nReport saved: {report_path.relative_to(BASE_DIR)}")
            for path in chart_paths:
                print(f"Chart saved: {path.relative_to(BASE_DIR)}")
        elif choice == "5":
            print("\nThanks for using the analyzer. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number from 1 to 5.")

if __name__ == "__main__":
    main()
