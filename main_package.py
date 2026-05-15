from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import TopStudentsAnalyser, GpaAnalyser  # Variant D + demo

if __name__ == "__main__":
    # --- file & folder checks ---
    fm = FileManager("students.csv")
    fm.check_file()
    fm.create_output_folder()

    # --- load CSV ---
    dl = DataLoader("students.csv")
    dl.load()
    dl.preview()

    # --- Task 5: Polymorphism ---
    print("-" * 30)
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
