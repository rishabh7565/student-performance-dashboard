# Dashboard verification

Run from the repository root after installing requirements.

```sh
python -m unittest -v test_dashboard
python generate_dataset.py --students 500 --seed 42 --output scratch/demo.csv --no-clobber
python audit.py scratch/demo.csv --strict
```

Use a new folder for each generation. The CSV and its DATASET_NOTE share a folder.
Expect 500 rows, 95.6% passing and 110 support flags. Audit returns 0 on success,
1 for discarded rows in strict mode and 2 for invalid input. Counts are sequential.
Incomplete records are removed before range checks and ID deduplication.

## Interactive acceptance checks

Run `python -m streamlit run app.py`. Choose one department and inspect the baseline
comparison. The All column must stay fixed. Set the hypothetical pass mark to 40
and check for zero change. Switch to high risk only and compare the displayed
count to the support CSV. Search by ID and remove IDs from the records download.
This is not anonymisation. Only use synthetic data. Clear all departments to
exercise the empty-state message, then restore a selection.
