# Student Performance and Attendance Dashboard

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
- [Manus-edited report (PDF)](Manus_Report.pdf) and [readable version](Manus_Report.md)
- [Short project report (PDF)](Project_Report.pdf) and [readable version](Project_Report.md)

**Important:** This dataset is synthetic. Correlations are not evidence of cause and effect. Academic risk flags are demonstration rules, not official college rules.

## Data note

The repository includes the dataset generator rather than a committed copy of the CSV. Run `python generate_dataset.py` before opening the dashboard; this produces `data/students.csv` locally with the fixed random seed.
