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

    def test_duplicates(self):
        data = generate_students(3)
        data["Student_ID"] = [" 001 ", "001", "001"]
        data.loc[0, "Gender"] = " "
        frame, report = self.clean(data)
        self.assertEqual(frame.Student_ID.tolist(), ["001"])
        self.assertEqual(report["incomplete"], 1)
        self.assertEqual(report["duplicate_ids"], 1)

    def test_ranges(self):
        data = generate_students(5)
        data.loc[0, "Attendance_Percentage"] = 101
        data.loc[1, "Daily_Study_Hours"] = 25
        data["Semester"] = [1, 1, 1.5, 0, 2]
        frame, report = self.clean(data)
        self.assertEqual(len(frame), 1)
        self.assertEqual(report["rows_removed"], 4)
        with self.assertRaises(ValueError):
            self.clean(data.iloc[:4])

    def test_support(self):
        data = generate_students(3)
        for field in ["Internal_Marks", "Assignment_Score", "Final_Exam_Marks",
                      "Previous_Semester_Marks"]:
            data[field] = 50
        data["Attendance_Percentage"] = [75, 74, 74]
        data["Daily_Study_Hours"] = [2, 2, 1]
        frame, _ = self.clean(data)
        self.assertEqual(frame.Risk_Flags.tolist(), [0, 1, 2])
        self.assertEqual(frame.At_Risk.tolist(), [False, False, True])
        self.assertIn("Study below 2h", frame.Support_Reasons.iloc[2])

    def test_filters(self):
        frame, _ = self.clean(generate_students())
        result = filter_students(frame, ["CSE"], [1, 2], ["Male"], True)
        expected = frame.query("Department == 'CSE' and Semester in [1, 2] and Gender == 'Male' and At_Risk")
        pd.testing.assert_frame_equal(result, expected)
        self.assertEqual(compute_kpis(filter_students(frame, [], [], [])), {})

    def test_constant_charts(self):
        from analysis import figure_heatmap, figure_relationship
        import matplotlib.pyplot as plt
        frame, _ = self.clean(generate_students(1))
        for chart in [figure_heatmap(frame), figure_relationship(
                frame, "Daily_Study_Hours", "One row")]:
            chart.canvas.draw()
            plt.close(chart)

