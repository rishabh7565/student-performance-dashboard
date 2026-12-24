"""Aggregate reports for a filtered synthetic student cohort."""
import pandas as pd
from analysis import GRADES


def grade_mix(frame):
    counts = pd.crosstab(frame["Department"], frame["Grade"])
    return counts.reindex(columns=GRADES, fill_value=0).rename_axis(columns=None)


def progress(frame, margin=5):
    """Measure absolute point changes; endpoints count as changes."""
    if margin <= 0:
        raise ValueError("Margin must be positive")
    delta = (frame["Overall_Marks"] - frame["Previous_Semester_Marks"]).round(2)
    direction = pd.Series("Stable", index=frame.index)
    direction.loc[delta >= margin] = "Improved"
    direction.loc[delta <= -margin] = "Declined"
    return pd.crosstab(frame["Department"], direction).reindex(
        columns=["Improved", "Stable", "Declined"], fill_value=0)

