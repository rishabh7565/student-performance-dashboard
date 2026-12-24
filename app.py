"""Simple Streamlit dashboard for synthetic student performance data."""
import matplotlib.pyplot as plt
import streamlit as st

from analysis import (
    DATA_PATH, prepare_data, compute_kpis, filter_students,
    department_summary, semester_summary, figure_department,
    figure_grade, figure_marks, figure_relationship, figure_heatmap,
    figure_boxplot
)
from generate_dataset import generate_students, save_dataset

st.set_page_config(page_title="Student Performance Dashboard", layout="wide")
st.title("Student Performance and Attendance Dashboard")
st.caption("Learning project using artificial data. No real student records.")


@st.cache_data
def load_data(version):
    if not DATA_PATH.exists():
        save_dataset(generate_students())
    return prepare_data(DATA_PATH)


def show(fig):
    st.pyplot(fig)
    plt.close(fig)


try:
    students, cleaning = load_data(DATA_PATH.stat().st_mtime_ns if DATA_PATH.exists() else None)
except (FileNotFoundError, ValueError) as error:
    st.error(str(error))
    st.stop()

st.sidebar.header("Filters")
departments = sorted(students["Department"].unique().tolist())
semesters = sorted(students["Semester"].unique().tolist())
genders = sorted(students["Gender"].unique().tolist())
chosen_departments = st.sidebar.multiselect("Department", departments, default=departments)
chosen_semesters = st.sidebar.multiselect("Semester", semesters, default=semesters)
chosen_genders = st.sidebar.multiselect("Gender", genders, default=genders)
only_risk = st.sidebar.checkbox("Only students needing support")
selected = filter_students(students, chosen_departments, chosen_semesters,
                           chosen_genders, only_risk)

grades = st.sidebar.multiselect("Grades", sorted(students["Grade"].unique()))
if grades:
    selected = selected[selected["Grade"].isin(grades)]
outcome = st.sidebar.radio("Result", ["All", "Pass", "Fail"])
if outcome != "All":
    selected = selected[selected["Result"] == outcome]

low, high = st.sidebar.slider("Attendance (%)", 0, 100, (0, 100))
selected = selected[selected["Attendance_Percentage"].between(low, high)]
st.sidebar.caption(f"Showing {len(selected)} of {len(students)} students")

if selected.empty:
    st.warning("No students match the current filters.")
    st.stop()

kpi = compute_kpis(selected)
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Students", kpi["total_students"])
c2.metric("Average marks", kpi["average_marks"])
c3.metric("Average attendance", f'{kpi["average_attendance"]}%')
c4.metric("Pass percentage", f'{kpi["pass_percentage"]}%')
c5.metric("At-risk students", kpi["at_risk_students"])

with st.expander("Compare selection with all students"):
    import pandas as pd
    comparison = pd.DataFrame({"Selection": kpi, "All": compute_kpis(students)})
    comparison["Difference"] = comparison["Selection"] - comparison["All"]
    st.dataframe(comparison.round(2))

overview, relations, support, records, notes = st.tabs([
    "Overview", "Relationships", "Academic Support", "Student Data", "Notes"
])

with overview:
    left, right = st.columns(2)
    with left:
        show(figure_department(selected))
        show(figure_marks(selected))
    with right:
        show(figure_grade(selected))
        st.subheader("Semester summary")
        st.dataframe(semester_summary(selected), hide_index=True)
    with st.expander("What if the pass threshold changes?"):
        target = st.slider("Hypothetical pass mark", 0, 100, 40)
        passing = int(selected["Overall_Marks"].ge(target).sum())
        change = passing - int(selected["Result"].eq("Pass").sum())
        st.metric("Simulated passes", passing, f"{change:+d} vs threshold 40")
        st.caption("Simulation only. Saved grades and exports remain unchanged.")
    st.subheader("Department summary")
    departments_table = department_summary(selected)
    st.dataframe(departments_table, hide_index=True)
    st.download_button("Download department statistics", departments_table.to_csv(index=False),
                       "departments.csv", "text/csv")

with relations:
    left, right = st.columns(2)
    with left:
        show(figure_relationship(selected, "Attendance_Percentage",
                                 "Attendance and exam marks"))
        show(figure_boxplot(selected))
    with right:
        show(figure_relationship(selected, "Daily_Study_Hours",
                                 "Study hours and exam marks"))
        if len(selected) >= 3:
            show(figure_heatmap(selected))
        else:
            st.info("Select at least three students for the correlation heatmap.")
    st.caption("Correlation shows association, not cause and effect.")

with support:
    st.subheader("Support by exam result")
    st.dataframe(pd.crosstab(selected["Result"], selected["Risk_Level"], margins=True))
    risk = selected[selected["At_Risk"]]
    st.write(f"Students requiring academic support: **{len(risk)}**")
    st.write("Two risk flags: medium; three or four: high.")
    if st.checkbox("Show high risk only"):
        risk = risk[risk["Risk_Level"] == "High"]
    risk = risk.sort_values(["Risk_Flags", "Overall_Marks"], ascending=[False, True])
    st.caption(f"{len(risk)} records in this export")
    if not risk.empty:
        reasons = risk["Support_Reasons"].str.split(", ").explode()
        st.bar_chart(reasons.value_counts())
        st.caption("A student may contribute to multiple reasons.")
    st.dataframe(risk, hide_index=True)
    st.download_button("Download support list", risk.to_csv(index=False),
                       "at_risk_students.csv", "text/csv")

with records:
    query = st.text_input("Search student records").strip()
    field = st.selectbox("Search in", ["All columns", *selected.columns])
    table = selected
    if query:
        source = table if field == "All columns" else table[[field]]
        matches = source.astype(str).apply(
            lambda column: column.str.contains(query, case=False, regex=False)
        ).any(axis=1)
        table = table[matches]
    st.caption(f"{len(table)} matching records")
    if not table.empty:
        with st.expander("Explain a student's overall score"):
            sid = st.selectbox("Student ID", table["Student_ID"].tolist())
            row = table.loc[table["Student_ID"] == sid].iloc[0]
            weights = pd.Series({"Internal_Marks": .30, "Assignment_Score": .10,
                                 "Final_Exam_Marks": .60})
            scores = row[weights.index].astype(float)
            st.dataframe(pd.DataFrame({"Score": scores, "Weight": weights,
                                       "Contribution": (weights * scores).round(2)}))
            st.write("Overall score", row["Overall_Marks"])
    st.dataframe(table, hide_index=True)
    if st.checkbox("Remove student IDs from CSV"):
        st.caption("Other fields may still identify individuals. Use synthetic data only.")
        table = table.drop(columns="Student_ID")
    st.download_button("Download selected records", table.to_csv(index=False),
                       "students_filtered.csv", "text/csv")

with notes:
    st.write("Overall marks = 30% internal + 10% assignments + 60% final exam.")
    st.write("Pass marks: 40. Grades: A+ 90+, A 80+, B 70+, C 60+, D 50+, E 40+, F below 40.")
    st.write("Support flags: attendance under 75%, overall marks under 50%, "
             "previous marks under 50%, or study hours under 2 per day.")
    st.write("At least two flags means a student is marked at risk.")
    st.write("These are project rules, not an official college policy.")
    st.subheader("Data cleaning summary")
    st.json(cleaning)

from cohorts import grade_mix

with overview:
    with st.expander("Grade mix by department"):
        mix = grade_mix(selected)
        if st.checkbox("Show percentages within each department"):
            mix = mix.div(mix.sum(axis=1), axis=0).mul(100).round(1)
        st.dataframe(mix)
        st.download_button("Download grade mix", mix.to_csv(), "grade_mix.csv", "text/csv")


from cohorts import progress

with relations:
    st.subheader("Change since previous semester")
    margin = st.slider("Minimum change in marks", 1, 25, 5)
    change_table = progress(selected, margin)
    st.bar_chart(change_table)
    st.dataframe(change_table)
    st.caption("Changes smaller than the chosen margin are grouped as stable.")


from cohorts import attendance_bands, components

with relations:
    with st.expander("Attendance bands and assessment profile"):
        st.dataframe(attendance_bands(selected))
        st.caption("Only bands containing students are displayed.")
        st.dataframe(components(selected))
        st.caption("Mean contribution is the average score times its assessment weight.")


from cohorts import support_capacity

with support:
    with st.expander("Plan support capacity"):
        st.caption("The current rule uses two flags. Clear the support-only filter "
                   "to include students outside the current queue.")
        capacity = support_capacity(selected)
        st.dataframe(capacity, hide_index=True)
        st.download_button("Download queue estimates", capacity.to_csv(index=False),
                           "capacity.csv", "text/csv")

