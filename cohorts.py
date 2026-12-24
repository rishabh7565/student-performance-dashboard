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


def attendance_bands(frame):
    labels = ["Below 60%", "60 to <75%", "75 to <85%", "85 to 100%"]
    band = pd.cut(frame["Attendance_Percentage"], [0, 60, 75, 85, 101],
                  labels=labels, right=False)
    work = frame.assign(Passing=frame["Result"].eq("Pass") * 100,
                        Support=frame["At_Risk"].astype(int) * 100)
    return work.groupby(band, observed=True).agg(
        Students=("Student_ID", "size"),
        Pass_percent=("Passing", "mean"),
        Support_percent=("Support", "mean")).round(2)


def support_capacity(frame):
    rows = []
    for threshold in range(1, 5):
        selected = frame["Risk_Flags"].ge(threshold)
        failed = frame["Result"].eq("Fail")
        rows.append({"Minimum flags": threshold, "Queue": int(selected.sum()),
                     "Failures in queue": int((failed & selected).sum()),
                     "Failures outside queue": int((failed & ~selected).sum())})
    return pd.DataFrame(rows)


def components(frame):
    weights = {"Internal_Marks": .30, "Assignment_Score": .10, "Final_Exam_Marks": .60}
    scores = frame[list(weights)]
    return pd.DataFrame({"Mean": scores.mean(), "Median": scores.median(),
                         "Below 40": scores.lt(40).sum(),
                         "Mean contribution": scores.mean() * pd.Series(weights)}).round(2)

