# Student Performance and Attendance Dashboard

[![Automated checks](https://github.com/rishabh7565/student-performance-dashboard/actions/workflows/analytics.yml/badge.svg?branch=main)](https://github.com/rishabh7565/student-performance-dashboard/actions/workflows/analytics.yml) · [Contribute](CONTRIBUTING.md) · [Explore the interactive browser edition](https://rishabh7565.github.io/students/)

A beginner-friendly data analytics dashboard made with **Python and Streamlit**.

This project uses **500 artificial student records** to explore marks, attendance, grades and academic support flags. No real students are included.

## Main features

- Filters for department, semester and gender
- Average marks, attendance, pass percentage and risk count
- Charts for marks, grades, departments and correlations
- Student records and CSV export
- Simple, rule-based academic support categories

## Run locally

Install Python 3.10 or newer, download this repository, and open a terminal inside the project folder.

```bash
python -m pip install -r requirements.txt
python generate_dataset.py
python -m streamlit run app.py
```

Open the local address shown by Streamlit (usually http://localhost:8501).

The generator creates `data/students.csv` using fixed seed 42, so the same 500 artificial records are recreated.

### Reproduce or customize the sample

Generate an independent dataset without overwriting the default CSV:

```bash
python generate_dataset.py --students 1000 --seed 7 --output data/alternate/students.csv --no-clobber
```

The `--no-clobber` option stops if the target CSV already exists. The dashboard reads `data/students.csv` by default; the alternate file is useful for separate experiments. Results from different seeds or sample sizes can differ from the baseline below.

### Run the analytics tests

```bash
python -m unittest discover -v
```

Tests run without starting the Streamlit UI. If the dashboard reports missing columns or no valid records, regenerate the synthetic default dataset instead of using real student data.

## Results from the seed-42 dataset

| Metric | Result |
| --- | ---: |
| Students | 500 |
| Average overall marks | 62.29 |
| Average attendance | 78.96% |
| Pass percentage | 95.6% |
| Students flagged for support | 110 |

Overall marks = 30% internal marks + 10% assignment marks + 60% final exam marks. A score of at least 40 is a pass.

## Project files

- `app.py` — dashboard interface
- `analysis.py` — simple preparation, statistics and charts
- `generate_dataset.py` — creates the original reproducible artificial dataset
- `requirements.txt` — Python dependencies
- [Short project report (PDF)](Project_Report.pdf) and [readable version](Project_Report.md)

**Important:** This dataset is synthetic. Correlations are not evidence of cause and effect. Academic risk flags are demonstration rules, not official college rules.

## Data note

The repository includes the dataset generator rather than a committed copy of the CSV. Run `python generate_dataset.py` before opening the dashboard; this produces `data/students.csv` locally with the fixed random seed.

## How the data moves

```mermaid
flowchart TD
  A[Seeded sample data] --> B[Python cleaning]
  B --> C[Marks and support rules]
  C --> D[Streamlit dashboard]
  C --> E[Cohort analysis]
  C --> F[Browser sample snapshot]
```

The portfolio edition uses a synthetic snapshot. Run Streamlit locally for the full filtering and export tools.

## Automated checks

Open the [latest workflow](https://github.com/rishabh7565/student-performance-dashboard/actions/workflows/analytics.yml) and expand the test steps for coverage summaries. Coverage measures the code exercised by the tests. It does not guarantee correctness. Dependabot checks dependencies weekly. Review changes before merging.
