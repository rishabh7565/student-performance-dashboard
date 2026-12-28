# Contributing to student-performance-dashboard

Search existing issues first. For a large change, describe the use case before starting. Fork the project and create a branch from main.

Use synthetic rows. Include the department filter and a boundary case such as exactly 40 marks or 75% attendance.

## Check your change

Use Python 3.12 in a virtual environment. Run from the project root.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -v
```

Keep the pull request focused. Include a regression test for a bug, the checks you ran and a screenshot for visible changes. Use synthetic examples only. Leave secrets, local databases and coverage output out of Git.
