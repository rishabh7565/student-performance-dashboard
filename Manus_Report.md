# Student Performance and Attendance Dashboard
## Manus-edited project report — readable GitHub transcription

**B.Tech Computer Science and Engineering**  
**Institution:** ABES Engineering College  
**Submitted to:** HCL  
**Academic session:** 2026–2027

This is a readable Markdown transcription of the supplied Manus-edited Word report. The original Word file contains screenshots and more detailed formatting. The roll number has been omitted from this public edition.

## Abstract
This project presents an interactive dashboard for studying student attendance and academic performance. The dashboard was developed using Python and Streamlit. It works with a synthetic dataset of 500 students from five departments and semesters 1 to 8. Pandas and NumPy prepare the data and calculate results. Matplotlib and Seaborn are used for charts. Since the dataset is artificial, the findings are suitable for learning and demonstration rather than decisions about real students.

## 1. Introduction
Student information is often kept in different spreadsheets. This makes it harder to compare attendance, marks, and study habits. The dashboard brings these values together, so users can filter, view charts, search records, and download data.

## 2. Objectives
- Calculate overall marks, average attendance, and pass percentage.
- Compare student performance by department and semester.
- Explore grade distribution and relationships between variables.
- Identify records that meet project-defined academic support conditions.
- Provide search, filters, and CSV export.

## 3. Tools and technologies
| Tool | Purpose |
| --- | --- |
| Python | Main programming language |
| Pandas and NumPy | Data preparation and calculations |
| Matplotlib and Seaborn | Charts and visualizations |
| Streamlit | Interactive dashboard |
| CSV and JSON | Input and exported data |

## 4. Dataset
The dataset was created with NumPy seed 42 and contains 500 artificial student records, covering five departments and semesters 1–8. No real student data is used.

The fields are Student_ID, Gender, Department, Semester, Attendance_Percentage, Daily_Study_Hours, Previous_Semester_Marks, Internal_Marks, Assignment_Score, and Final_Exam_Marks.

## 5. Methodology
The workflow is: load data → validate and clean → calculate overall marks, grades and support flags → calculate summary measures and correlations → show visualizations in Streamlit → export selected results.

The source report states that the original dataset had 500 rows before and after cleaning, with no missing or invalid values, duplicate records, or duplicated identifiers removed.

**Overall marks:** 30% internal marks + 10% assignment score + 60% final exam marks.  
**Pass:** overall marks of at least 40.  
**Grades:** A+ ≥90; A 80–89.99; B 70–79.99; C 60–69.99; D 50–59.99; E 40–49.99; F below 40.

**Support rules:** attendance below 75%, overall marks below 50, previous semester marks below 50, and daily study hours below 2. At least two flags mean the record is at risk. Two flags indicate medium risk and three or four indicate high risk. These are project-defined rules, not institutional policy.

## 6. Implementation
The full project originally included `generate_dataset.py` for creating synthetic records, `analysis.py` for processing and calculations, `app.py` for the dashboard, tests for analysis and application behavior, and exported charts/results. The GitHub edition keeps a beginner-friendly implementation of the same dataset generation and academic rules.

Run `python -m pip install -r requirements.txt`, `python generate_dataset.py`, and then `python -m streamlit run app.py`.

## 7. Dashboard screenshots and explanation
The supplied Word report contains six figures: dashboard overview and filters; marks histogram; scatter plots, box plot and Pearson heatmap; academic support table; filtered searchable student data; and grading/cleaning information.

## 8. Results and findings
| Measure | Result |
| --- | ---: |
| Students | 500 |
| Average overall marks | 62.29 |
| Average final exam marks | 59.49 |
| Average attendance | 78.96% |
| Pass / fail | 478 / 22 |
| At risk | 110 (22%) |
| Medium / high risk | 65 / 45 |

CSE had the highest mean overall marks (63.69) and CE had the lowest (61.09). Those below 75% attendance averaged 56.4 overall marks, compared with 65.2 for those at or above 75%.

**Pearson correlation with final exam marks:** attendance 0.38, daily study hours 0.30, previous semester marks 0.61, internal marks 0.61, and assignment score 0.50.

**Grade counts:** A+ 7, A 34, B 109, C 135, D 125, E 68, F 22.

The correlations reflect generated data and do not establish real-world cause and effect.

## 9. Limitations
The dataset is artificial. Risk flags are simple rules, not a validated predictive model. Actual student data would require permission, privacy safeguards, validation, and supervision.

## 10. Future scope
Use authorized anonymized college data, allow configurable grading rules, study changes across semesters, and add secure access controls.

## 11. Conclusion
The dashboard demonstrates data checking, calculations, visualizations, interactive filters and a rule-based support system. It is appropriate as a learning project, but real institutional use would require additional checks.

## References
Official documentation for Python, Pandas, NumPy, Matplotlib, Seaborn, and Streamlit.
