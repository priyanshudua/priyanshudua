"""Turn an endpoint inventory CSV into a maintenance queue."""
import csv
from io import StringIO
from pathlib import Path
import sys
import unittest

SAMPLE = """asset,free_gb,total_gb,days_since_patch
LAB-01,12,256,12
LAB-02,90,256,46
LAB-03,10,100,30
LAB-04,4,128,65
"""


def review(stream):
    seen = set()
    for row in csv.DictReader(stream):
        asset = row["asset"].strip().upper()
        free, total, age = (int(row[k]) for k in ("free_gb", "total_gb", "days_since_patch"))
        if not asset or asset in seen or not 0 <= free <= total or total <= 0 or age < 0:
            raise ValueError(f"Invalid or duplicate inventory record: {asset}")
        seen.add(asset)
        actions = []
        if free * 10 < total:
            actions.append("Review storage")
        if age > 30:
            actions.append("Check patch status")
        if actions:
            yield asset, " + ".join(actions)


class TestReview(unittest.TestCase):
    def test_thresholds(self):
        self.assertEqual(dict(review(StringIO(SAMPLE))), {
            "LAB-01": "Review storage", "LAB-02": "Check patch status",
            "LAB-04": "Review storage + Check patch status"})

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            list(review(StringIO(SAMPLE + "lab-01,10,100,20\n")))

    def test_invalid_capacity(self):
        with self.assertRaises(ValueError):
            list(review(StringIO(SAMPLE + "LAB-05,50,0,10\n")))


if __name__ == "__main__":
    try:
        with (Path(sys.argv[1]).open(encoding="utf-8-sig", newline="")
              if len(sys.argv) > 1 else StringIO(SAMPLE)) as stream:
            results = list(review(stream))
    except (OSError, KeyError, AttributeError, TypeError, ValueError) as error:
        sys.exit(f"Check CSV columns and values: {error}")
    print(f"{len(results)} devices need review")
    for asset, actions in results:
        print(asset, "|", actions)
