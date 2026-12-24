"""Print aggregate diagnostics without student identifiers."""
import argparse
import json
from analysis import DATA_PATH, compute_kpis, prepare_data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", default=DATA_PATH)
    parser.add_argument("--strict", action="store_true",
                        help="Exit with status 1 if any rows are removed")
    args = parser.parse_args()
    try:
        frame, report = prepare_data(args.csv)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps({"cleaning": report, "metrics": compute_kpis(frame)}, indent=2))
    if args.strict and report["rows_removed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
