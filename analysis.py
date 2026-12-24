"""Straightforward data cleaning, calculations and charts for the dashboard."""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATA_PATH = Path(__file__).parent / "data" / "students.csv"
REQUIRED = [
    "Student_ID", "Gender", "Department", "Semester",
    "Attendance_Percentage", "Daily_Study_Hours", "Previous_Semester_Marks",
    "Internal_Marks", "Assignment_Score", "Final_Exam_Marks",
]
NUMBERS = [
    "Attendance_Percentage", "Daily_Study_Hours", "Previous_Semester_Marks",
    "Internal_Marks", "Assignment_Score", "Final_Exam_Marks",
]
GRADES = ["A+", "A", "B", "C", "D", "E", "F"]


def prepare_data(path=DATA_PATH):
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"Missing dataset: {path}. Run python generate_dataset.py")
    df = pd.read_csv(path, dtype={"Student_ID": "string"})
    missing = sorted(set(REQUIRED) - set(df.columns))
    if missing:
        raise ValueError("Missing columns: " + ", ".join(missing))
    report = {"rows_before": len(df)}
    for field in ["Student_ID", "Gender", "Department"]:
        df[field] = df[field].astype("string").str.strip().replace("", pd.NA)
    for col in NUMBERS + ["Semester"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=REQUIRED).copy()
    report["incomplete"] = report["rows_before"] - len(df)
    percentages = [c for c in NUMBERS if c != "Daily_Study_Hours"]
    valid = df[percentages].ge(0).all(axis=1) & df[percentages].le(100).all(axis=1)
    report["invalid_percentages"] = int((~valid).sum())
    df = df.loc[valid].copy()
    term = df["Semester"]
    plausible = df["Daily_Study_Hours"].between(0, 24) & term.ge(1) & term.mod(1).eq(0)
    report["invalid_time_or_term"] = int((~plausible).sum())
    df = df.loc[plausible].copy()
    report["duplicate_ids"] = int(df["Student_ID"].duplicated().sum())
    df = df.drop_duplicates(subset=["Student_ID"]).copy()
    report["rows_after"] = len(df)
    report["rows_removed"] = report["rows_before"] - len(df)
    if df.empty:
        raise ValueError("No valid student records were found.")
    df["Overall_Marks"] = (
        0.30 * df["Internal_Marks"]
        + 0.10 * df["Assignment_Score"]
        + 0.60 * df["Final_Exam_Marks"]
    ).round(2)
    df["Result"] = df["Overall_Marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")
    df["Grade"] = pd.cut(
        df["Overall_Marks"], bins=[-1, 40, 50, 60, 70, 80, 90, 101],
        right=False, labels=["F", "E", "D", "C", "B", "A", "A+"]
    ).astype(str)
    df["Performance_Category"] = pd.cut(
        df["Overall_Marks"], bins=[-1, 50, 65, 80, 101], right=False,
        labels=["Needs Improvement", "Average", "Good", "Excellent"]
    ).astype(str)
    rules = pd.DataFrame({
        "Attendance below 75%": df["Attendance_Percentage"] < 75,
        "Marks below 50": df["Overall_Marks"] < 50,
        "Prior marks below 50": df["Previous_Semester_Marks"] < 50,
        "Study below 2h": df["Daily_Study_Hours"] < 2,
    })
    df["Risk_Flags"] = rules.sum(axis=1)
    df["Support_Reasons"] = rules.apply(lambda row: ", ".join(row.index[row]), axis=1)
    df["At_Risk"] = df["Risk_Flags"] >= 2
    df["Risk_Level"] = df["Risk_Flags"].map(
        {0: "Low", 1: "Low", 2: "Medium", 3: "High", 4: "High"})
    return df, report


def compute_kpis(df):
    if df.empty:
        return {}
    return {
        "total_students": len(df),
        "average_marks": round(df["Overall_Marks"].mean(), 2),
        "average_attendance": round(df["Attendance_Percentage"].mean(), 2),
        "pass_percentage": round(100 * df["Result"].eq("Pass").mean(), 2),
        "at_risk_students": int(df["At_Risk"].sum()),
    }


def filter_students(df, departments, semesters, genders, only_risk=False):
    selected = df[
        df["Department"].isin(departments)
        & df["Semester"].isin(semesters)
        & df["Gender"].isin(genders)
    ]
    return selected[selected["At_Risk"]] if only_risk else selected


def department_summary(df):
    return df.groupby("Department", as_index=False).agg(
        Students=("Student_ID", "count"),
        Average_Marks=("Overall_Marks", "mean"),
        Attendance=("Attendance_Percentage", "mean"),
        Support=("At_Risk", "sum"),
        Pass_Percent=("Result", lambda values: 100 * values.eq("Pass").mean())
    ).round(2)


def semester_summary(df):
    return df.groupby("Semester", as_index=False).agg(
        Students=("Student_ID", "count"),
        Average_Marks=("Overall_Marks", "mean"),
        Median=("Overall_Marks", "median"),
        Q1=("Overall_Marks", lambda x: x.quantile(.25)),
        Q3=("Overall_Marks", lambda x: x.quantile(.75))
    ).round(2)


def figure_department(df):
    fig, ax = plt.subplots(figsize=(7, 4))
    df.groupby("Department")["Overall_Marks"].mean().sort_index().plot.bar(ax=ax)
    ax.set_title("Average marks by department")
    ax.set_ylabel("Overall marks")
    ax.set_xlabel("Department")
    fig.tight_layout()
    return fig


def figure_grade(df):
    counts = df["Grade"].value_counts().reindex(GRADES, fill_value=0)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(counts.index, counts.values)
    ax.set_title("Grade distribution")
    ax.set_xlabel("Grade")
    ax.set_ylabel("Number of students")
    fig.tight_layout()
    return fig


def figure_marks(df):
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(df["Overall_Marks"], bins=15, edgecolor="white")
    ax.axvline(40, linestyle="--", color="black", label="Pass mark (40)")
    ax.set_title("Distribution of overall marks")
    ax.set_xlabel("Marks")
    ax.set_ylabel("Students")
    ax.legend()
    fig.tight_layout()
    return fig


def figure_relationship(df, x, title):
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.regplot(data=df, x=x, y="Final_Exam_Marks", ax=ax,
                fit_reg=len(df) >= 3 and df[x].nunique() > 1, ci=None,
                scatter_kws={"alpha": .4}, line_kws={"color": "black"})
    ax.set_title(title)
    fig.tight_layout()
    return fig


def figure_heatmap(df):
    columns = ["Attendance_Percentage", "Daily_Study_Hours",
               "Previous_Semester_Marks", "Internal_Marks",
               "Assignment_Score", "Final_Exam_Marks"]
    fig, ax = plt.subplots(figsize=(8, 5))
    matrix = df[columns].corr()
    if matrix.isna().all().all():
        ax.text(.5, .5, "No varying scores in this selection", ha="center")
        ax.set_axis_off()
    else:
        sns.heatmap(matrix, annot=True, fmt=".2f", cmap="coolwarm",
                    vmin=-1, vmax=1, center=0, ax=ax)
    ax.set_title("Pearson correlation")
    fig.tight_layout()
    return fig


def figure_boxplot(df):
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.boxplot(data=df, x="Department", y="Overall_Marks", ax=ax)
    ax.set_title("Marks by department")
    fig.tight_layout()
    return fig
