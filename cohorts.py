"""Aggregate reports for a filtered synthetic student cohort."""
import pandas as pd
from analysis import GRADES


def grade_mix(frame):
    counts = pd.crosstab(frame["Department"], frame["Grade"])
    return counts.reindex(columns=GRADES, fill_value=0).rename_axis(columns=None)

