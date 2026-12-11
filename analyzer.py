"""Data loading, validation, GPA calculation, and class statistics."""
import pandas as pd

REQUIRED_COLUMNS = {
    "student_id", "name", "subject", "marks", "max_marks",
    "classes_attended", "total_classes"
}

def load_student_data(file_path):
    """Read and validate the student CSV file."""
    df = pd.read_csv(file_path)
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"CSV is missing columns: {', '.join(sorted(missing))}")
    if df.empty:
        raise ValueError("The CSV file contains no student records.")

    numeric = ["marks", "max_marks", "classes_attended", "total_classes"]
    for column in numeric:
        df[column] = pd.to_numeric(df[column], errors="coerce")
    if df[numeric].isna().any().any():
        raise ValueError("Marks and attendance columns must contain numbers.")
    if (df["max_marks"] <= 0).any() or (df["total_classes"] <= 0).any():
        raise ValueError("Maximum marks and total classes must be greater than zero.")
    if ((df["marks"] < 0) | (df["marks"] > df["max_marks"])).any():
        raise ValueError("Marks must be between 0 and max_marks.")
    if ((df["classes_attended"] < 0) |
        (df["classes_attended"] > df["total_classes"])).any():
        raise ValueError("Classes attended must be between 0 and total_classes.")

    # Attendance should be the same on each subject row for a student.
    attendance_counts = df.groupby("student_id")[["classes_attended", "total_classes"]].nunique()
    if (attendance_counts > 1).any().any():
        raise ValueError("Attendance values must be consistent across each student's rows.")
    return df

def build_student_summary(df):
    """Create one summary row per student; GPA is percentage divided by ten."""
    work = df.copy()
    work["percentage"] = (work["marks"] / work["max_marks"]) * 100

    summary = work.groupby(["student_id", "name"], as_index=False).agg(
        average_percentage=("percentage", "mean"),
        subjects_count=("subject", "nunique"),
        classes_attended=("classes_attended", "first"),
        total_classes=("total_classes", "first"),
    )
    summary["gpa"] = (summary["average_percentage"] / 10).round(2)
    summary["attendance_percent"] = (
        summary["classes_attended"] / summary["total_classes"] * 100
    ).round(2)
    return summary.sort_values("student_id").reset_index(drop=True)

def class_summary(summary):
    """Calculate overall class metrics from student-level results."""
    return {
        "student_count": int(len(summary)),
        "class_average": float(summary["average_percentage"].mean()),
        "average_gpa": float(summary["gpa"].mean()),
        "average_attendance": float(summary["attendance_percent"].mean()),
        "low_attendance_count": int((summary["attendance_percent"] < 75).sum()),
    }
