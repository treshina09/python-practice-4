class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


# ─── Variant D ────────────────────────────────────────────────────────────────
class TopStudentsAnalyser(DataAnalyser):
    """Variant D — top 10 % of students by GPA."""

    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        try:
            valid = list(filter(lambda s: s.get("GPA", "").strip() != "", self.students))

            parsed = []
            for s in valid:
                try:
                    parsed.append({**s, "_gpa": float(s["GPA"])})
                except ValueError:
                    pass

            if not parsed:
                raise ValueError("No valid GPA values found in dataset.")

            sorted_students = sorted(parsed, key=lambda s: s["_gpa"], reverse=True)
            top_count = max(1, len(sorted_students) // 10)
            top_students = sorted_students[:top_count]

            self.result = {
                "total_students": len(self.students),
                "top_10": [
                    {
                        "GPA": s["_gpa"],
                        "study_hours_per_day": s.get("study_hours_per_day", "N/A"),
                        "sleep_hours": s.get("sleep_hours", "N/A"),
                        "final_exam_score": s.get("final_exam_score", "N/A"),
                        "country": s.get("country", "N/A"),
                    }
                    for s in top_students
                ],
            }
        except Exception as e:
            print(f"[ERROR] Analysis failed: {e}")
            raise

    def print_results(self):
        print("=" * 30)
        print("TOP STUDENTS ANALYSIS REPORT")
        print("=" * 30)
        scalar_result = {k: v for k, v in self.result.items() if k != "top_10"}
        original_result = self.result
        self.result = scalar_result
        super().print_results()
        self.result = original_result
        top = self.result.get("top_10", [])
        print(f"top_10 count: {len(top)}")
        print("Sample top students (first 5):")
        for s in top[:5]:
            print(f"  GPA={s['GPA']:.2f}  study_h={s['study_hours_per_day']}"
                  f"  sleep_h={s['sleep_hours']}  exam={s['final_exam_score']}"
                  f"  country={s['country']}")
        print("=" * 30)

    def __str__(self):
        return f"TopStudentsAnalyser: Top 10% by GPA, {len(self.students)} students"


# ─── Variant A (used for polymorphism demo) ───────────────────────────────────
class GpaAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        try:
            gpas = []
            for s in self.students:
                try:
                    gpas.append(float(s["GPA"]))
                except (ValueError, KeyError):
                    pass

            if not gpas:
                raise ValueError("No valid GPA values found.")

            high = list(filter(lambda g: g > 3.5, gpas))

            self.result = {
                "total_students": len(self.students),
                "average_gpa": round(sum(gpas) / len(gpas), 2),
                "max_gpa": max(gpas),
                "min_gpa": min(gpas),
                "high_performers": len(high),
            }
        except Exception as e:
            print(f"[ERROR] GpaAnalyser failed: {e}")
            raise

    def print_results(self):
        print("=" * 30)
        print("GPA ANALYSIS REPORT")
        print("=" * 30)
        super().print_results()
        print("=" * 30)

    def __str__(self):
        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"
