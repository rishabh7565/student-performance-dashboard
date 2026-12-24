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

