"""CSV report and Matplotlib chart generation."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # Allows chart generation without opening a desktop window.
import matplotlib.pyplot as plt

def save_report(summary, stats, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    report = summary.copy()
    report["attendance_status"] = report["attendance_percent"].apply(
        lambda value: "LOW" if value < 75 else "OK"
    )
    report_path = output_dir / "student_performance_report.csv"
    report.to_csv(report_path, index=False)

    text_path = output_dir / "class_summary.txt"
    with text_path.open("w", encoding="utf-8") as file:
        file.write("STUDENT GRADE & ATTENDANCE REPORT\n")
        file.write("=" * 38 + "\n")
        file.write(f"Number of students: {stats['student_count']}\n")
        file.write(f"Class average: {stats['class_average']:.2f}%\n")
        file.write(f"Average GPA: {stats['average_gpa']:.2f}/10\n")
        file.write(f"Average attendance: {stats['average_attendance']:.2f}%\n")
        file.write(f"Students below 75% attendance: {stats['low_attendance_count']}\n")
        file.write("\nAttendance threshold: 75%\n")
        file.write("GPA formula: average subject percentage / 10\n")
    return report_path

def create_charts(summary, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    paths = []

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(summary["name"], summary["gpa"])
    ax.set_title("Student GPA Comparison")
    ax.set_ylabel("GPA (out of 10)")
    ax.set_ylim(0, 10)
    ax.tick_params(axis="x", rotation=35)
    fig.tight_layout()
    path = output_dir / "gpa_comparison.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    paths.append(path)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(summary["name"], summary["attendance_percent"])
    ax.axhline(75, linestyle="--", label="75% minimum threshold")
    ax.set_title("Student Attendance")
    ax.set_ylabel("Attendance (%)")
    ax.set_ylim(0, 105)
    ax.tick_params(axis="x", rotation=35)
    ax.legend()
    fig.tight_layout()
    path = output_dir / "attendance_comparison.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    paths.append(path)
    return paths
