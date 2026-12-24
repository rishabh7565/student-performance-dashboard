"""Create 500 reproducible artificial student records. No real student data."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd

DEPARTMENTS = ["CSE", "ECE", "EE", "ME", "CE"]
WEIGHTS = [0.30, 0.22, 0.16, 0.17, 0.15]
EFFECT = {"CSE": 2.0, "ECE": 1.0, "EE": 0.0, "ME": -1.0, "CE": -1.5}
OUTPUT = Path(__file__).parent / "data" / "students.csv"


def clip(values, low, high):
    return np.round(np.clip(values, low, high), 1)


def generate_students(n_students=500, seed=42):
    if n_students < 1 or seed < 0:
        raise ValueError("Use a positive student count and nonnegative seed.")
    rng = np.random.default_rng(seed)
    student_ids = [f"STU{i:04d}" for i in range(1, n_students + 1)]
    gender = rng.choice(["Male", "Female", "Other"], n_students, p=[0.52, 0.46, 0.02])
    department = rng.choice(DEPARTMENTS, n_students, p=WEIGHTS)
    semester = rng.integers(1, 9, n_students)
    ability = rng.normal(0, 1, n_students)

    attendance = clip(80 + 4 * ability + rng.normal(0, 9, n_students), 35, 100)
    study_hours = clip(3.4 + 0.4 * ability + rng.normal(0, 1.1, n_students), 0.3, 8)
    previous = clip(64 + 11 * ability + rng.normal(0, 8, n_students), 20, 100)
    internal = clip(66 + 10 * ability + 0.15 * (attendance - 80)
                    + rng.normal(0, 8, n_students), 15, 100)
    assignment = clip(71 + 8 * ability + rng.normal(0, 10, n_students), 15, 100)
    bonus = np.array([EFFECT[d] for d in department])
    final = clip(60 + 10 * ability + 0.20 * (attendance - 80)
                 + 1.5 * (study_hours - 3.4) + bonus
                 + rng.normal(0, 10, n_students), 5, 100)

    frame = pd.DataFrame({
        "Student_ID": student_ids,
        "Gender": gender,
        "Department": department,
        "Semester": semester,
        "Attendance_Percentage": attendance,
        "Daily_Study_Hours": study_hours,
        "Previous_Semester_Marks": previous,
        "Internal_Marks": internal,
        "Assignment_Score": assignment,
        "Final_Exam_Marks": final,
    })
    frame.attrs["seed"] = seed
    return frame


def save_dataset(df, output_path=OUTPUT):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    (path.parent / "DATASET_NOTE.txt").write_text(
        f"SYNTHETIC DATASET. Rows {len(df)}, seed {df.attrs.get('seed', 'unknown')}. No real students.\n",
        encoding="utf-8")
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--students", type=int, default=500)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", default=str(OUTPUT))
    parser.add_argument("--no-clobber", action="store_true", help="Stop if CSV exists")
    args = parser.parse_args()
    if args.no_clobber and Path(args.output).exists():
        parser.error("Output already exists. Choose another --output.")
    file_path = save_dataset(generate_students(args.students, args.seed), args.output)
    print(f"Created {file_path}")
