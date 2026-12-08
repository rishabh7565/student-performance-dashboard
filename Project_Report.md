# Student Performance and Attendance Dashboard — Project Report

## Project overview
This project shows student performance and attendance in an interactive dashboard. It is built using Python and Streamlit and works with 500 artificial student records. The dashboard helps users understand marks, attendance, grades and basic academic support rules.

## Objectives
The main goals are to calculate average marks and attendance, compare departments, show grades, explore relationships, search student records, and export selected data.

## Tools used
Python, Pandas and NumPy for processing; Matplotlib and Seaborn for charts; and Streamlit for the dashboard.

## Dataset and preparation
The synthetic dataset contains 500 records from five departments and semesters 1–8. It includes department, semester, attendance, study hours, previous marks, internal marks, assignment score, and final exam marks. The data is checked for duplicates and missing values.

## Calculations
Overall marks = 0.30 × internal + 0.10 × assignment + 0.60 × final exam. Students with at least 40 overall marks are treated as passing.

The project flags records for academic support when at least two of these conditions hold: attendance under 75%, overall marks under 50, previous marks under 50, or daily study hours under two.

## Results from the original seed-42 dataset
| Metric | Result |
| --- | ---: |
| Total students | 500 |
| Average overall marks | 62.29 |
| Average final exam marks | 59.49 |
| Average attendance | 78.96% |
| Passed / failed | 478 / 22 |
| Flagged for academic support | 110 |
| Medium / high risk | 65 / 45 |

In this artificial dataset, students with attendance of at least 75% averaged 65.2 marks, while those below 75% averaged 56.4 marks. These results cannot establish causation.

## Conclusion
The dashboard demonstrates a complete beginner-level workflow: creating data, cleaning it, calculating results, producing charts, and sharing results through an app. Real college use would require authorized data and stronger validation.

## Running the project
Install dependencies with `python -m pip install -r requirements.txt`, then run `python generate_dataset.py` and `python -m streamlit run app.py`.
