import unittest
import pandas as pd
from cohorts import grade_mix, progress, attendance_bands, support_capacity, components


class CohortTests(unittest.TestCase):
    def test_sparse_grades(self):
        frame = pd.DataFrame({"Department": ["A", "B", "B"], "Grade": ["A+", "B", "F"]})
        table = grade_mix(frame)
        self.assertEqual(table.sum(axis=1).tolist(), [1, 2])
        self.assertEqual(table["C"].sum(), 0)
        self.assertEqual(table.loc["B", "F"], 1)

    def test_margin(self):
        frame = pd.DataFrame({"Department": ["A"] * 4, "Overall_Marks": [45, 46, 55, 70],
                              "Previous_Semester_Marks": [50] * 4}, index=[2, 9, 11, 20])
        self.assertEqual(progress(frame).loc["A"].tolist(), [2, 1, 1])
        with self.assertRaises(ValueError):
            progress(frame, 0)

    def test_attendance(self):
        frame = pd.DataFrame({"Student_ID": range(5), "Attendance_Percentage": [0, 60, 75, 85, 100],
                              "Result": ["Fail"] * 4 + ["Pass"], "At_Risk": [True] * 5})
        groups = attendance_bands(frame)
        self.assertEqual(groups.Students.tolist(), [1, 1, 1, 2])
        self.assertEqual(groups.Pass_percent.iloc[-1], 50)

    def test_weights(self):
        frame = pd.DataFrame({"Internal_Marks": [70], "Assignment_Score": [80],
                              "Final_Exam_Marks": [35]})
        self.assertEqual(components(frame)["Mean contribution"].sum(), 50)

    def test_capacity(self):
        frame = pd.DataFrame({"Risk_Flags": [0, 1, 2, 3, 4],
                              "Result": ["Pass", "Fail", "Pass", "Fail", "Fail"]})
        table = support_capacity(frame)
        self.assertEqual(table.Queue.tolist(), [4, 3, 2, 1])
        total = table["Failures in queue"] + table["Failures outside queue"]
        self.assertTrue(total.eq(3).all())

