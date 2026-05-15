import os

from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import TopStudentsAnalyser, GpaAnalyser


# ─────────────────────────────────────────────
# Standalone helper functions
# ─────────────────────────────────────────────

def get_top_student(students):
    """Return the student dict with the highest GPA."""
    valid = [s for s in students if s.get("GPA", "").strip() != ""]
    return max(valid, key=lambda s: float(s["GPA"]))


def get_average_gpa(students):
    """Return the average GPA across all students as a float."""
    gpas = []
    for s in students:
        try:
            gpas.append(float(s["GPA"]))
        except (ValueError, KeyError):
            pass
    return round(sum(gpas) / len(gpas), 2) if gpas else 0.0


def filter_by_country(students, country):
    """Return a list of students from the given country (case-insensitive)."""
    return list(filter(
        lambda s: s.get("country", "").strip().lower() == country.lower(),
        students
    ))


def count_high_sleepers(students, min_hours=7):
    """Return count of students who sleep >= min_hours per night."""
    return len(list(filter(
        lambda s: float(s.get("sleep_hours", 0)) >= min_hours,
        students
    )))


def get_summary(students):
    """Return a dict with quick stats: total, avg_gpa, avg_exam, avg_study."""
    total = len(students)
    gpas, exams, study = [], [], []
    for s in students:
        try:
            gpas.append(float(s["GPA"]))
            exams.append(float(s["final_exam_score"]))
            study.append(float(s["study_hours_per_day"]))
        except (ValueError, KeyError):
            pass
    return {
        "total": total,
        "avg_gpa": round(sum(gpas) / len(gpas), 2) if gpas else 0.0,
        "avg_exam_score": round(sum(exams) / len(exams), 2) if exams else 0.0,
        "avg_study_hours": round(sum(study) / len(study), 2) if study else 0.0,
    }


def print_summary(students):
    """Print a quick stats summary to the console."""
    s = get_summary(students)
    print("\n--- Dataset Summary ---")
    print(f"  Total students    : {s['total']}")
    print(f"  Average GPA       : {s['avg_gpa']}")
    print(f"  Average exam score: {s['avg_exam_score']}")
    print(f"  Average study h/d : {s['avg_study_hours']}")
    print("-" * 25)


# ─────────────────────────────────────────────
# main
# ─────────────────────────────────────────────
if __name__ == "__main__":

    # --- file & folder checks (os module) ---
    fm = FileManager("students.csv")
    fm.check_file()
    fm.create_output_folder()

    # --- load CSV ---
    dl = DataLoader("students.csv")
    dl.load()
    dl.preview()

    # --- helper functions ---
    print_summary(dl.students)

    top = get_top_student(dl.students)
    print(f"Top student by GPA: GPA={top['GPA']}  country={top.get('country', 'N/A')}"
          f"  exam={top.get('final_exam_score', 'N/A')}")

    avg = get_average_gpa(dl.students)
    print(f"Average GPA (all students): {avg}")

    usa_students = filter_by_country(dl.students, "USA")
    print(f"Students from USA: {len(usa_students)}")

    high_sleepers = count_high_sleepers(dl.students, min_hours=7)
    print(f"Students sleeping 7+ hours: {high_sleepers}")

    # --- Task 5: Polymorphism ---
    print("\n" + "-" * 30)
    print("Running all analysers:")
    print("-" * 30)

    analysers = [
        TopStudentsAnalyser(dl.students),   # Variant D — primary
        GpaAnalyser(dl.students),           # Variant A — polymorphism demo
    ]

    for a in analysers:
        print(a)
        a.analyse()
        a.print_results()

    # --- Task 4: Report ---
    saver = ResultSaver(analysers[0].result, "output/result.json")
    report = Report(analysers[0], saver)
    report.generate()
