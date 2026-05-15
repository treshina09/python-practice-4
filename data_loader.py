import csv


class DataLoader:
    def __init__(self, filepath):
        self.filepath = filepath
        self.students = []

    def load(self):
        try:
            with open(self.filepath, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                self.students = [row for row in reader]
            print(f"[OK] Loaded {len(self.students)} students from {self.filepath}")
        except FileNotFoundError:
            print(f"[ERROR] Could not open {self.filepath}")
            raise
        except Exception as e:
            print(f"[ERROR] Unexpected error while loading data: {e}")
            raise

    def preview(self, n=3):
        print(f"\n--- Preview (first {n} rows) ---")
        for row in self.students[:n]:
            print(row)
        print()
