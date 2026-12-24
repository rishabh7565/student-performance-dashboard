import tempfile
import unittest
from pathlib import Path

import pandas as pd
from analysis import compute_kpis, prepare_data, filter_students
from generate_dataset import generate_students


class DashboardTests(unittest.TestCase):
    def clean(self, frame):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.csv"
            frame.to_csv(path, index=False)
            return prepare_data(path)

    def test_reference(self):
        frame, report = self.clean(generate_students())
        self.assertEqual(report["rows_removed"], 0)
        self.assertEqual(compute_kpis(frame), dict(total_students=500,
            average_marks=62.29, average_attendance=78.96,
            pass_percentage=95.6, at_risk_students=110))

    def test_grades(self):
        data = generate_students(8)
        for field in ["Internal_Marks", "Assignment_Score", "Final_Exam_Marks"]:
            data[field] = [39.9, 40, 50, 60, 70, 80, 90, 100]
        frame, _ = self.clean(data)
        self.assertEqual(frame.Grade.tolist(), ["F", "E", "D", "C", "B", "A", "A+", "A+"])
        self.assertEqual(frame.Result.tolist(), ["Fail"] + ["Pass"] * 7)

