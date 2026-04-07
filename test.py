import csv
from io import StringIO
from collections import defaultdict


def summarize_csv(csv_text: str, group_by: str, sum_column: str) -> dict:
    """
    Groups rows by a column and sums a numeric column for each group.

    Args:
        csv_text: Raw CSV string (including headers).
        group_by: Column name to group rows by.
        sum_column: Column name with numeric values to sum.

    Returns:
        A dict mapping each group key to its total.
    """
    reader = csv.DictReader(StringIO(csv_text))
    totals = defaultdict(float)

    for row in reader:
        key = row[group_by].strip()
        totals[key] += float(row[sum_column])

    return dict(sorted(totals.items(), key=lambda x: x[1], reverse=True))


def filter_csv(csv_text: str, column: str, min_value: float) -> list[dict]:
    """
    Filters CSV rows where a numeric column meets a minimum threshold.

    Args:
        csv_text: Raw CSV string (including headers).
        column: Column name to filter on.
        min_value: Minimum value (inclusive) to keep a row.

    Returns:
        A list of row dicts that pass the filter.
    """
    reader = csv.DictReader(StringIO(csv_text))
    return [row for row in reader if float(row[column]) >= min_value]


# --- Quick demo ---
# if __name__ == "__main__":
#     sample = """name,department,sales
# Alice,Engineering,1200
# Bob,Marketing,800
# Carol,Engineering,950
# Dave,Marketing,1100
# Eve,Engineering,300
# Frank,Sales,2000"""

#     print("=== Sales by Department ===")
#     for dept, total in summarize_csv(sample, "department", "sales").items():
#         print(f"  {dept}: {total:.0f}")

#     print("\n=== Rows with sales >= 1000 ===")
#     for row in filter_csv(sample, "sales", 1000):
#         print(f"  {row['name']} ({row['department']}): {row['sales']}")