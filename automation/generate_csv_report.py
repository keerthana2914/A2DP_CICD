import csv
import xml.etree.ElementTree as ET
from pathlib import Path

project_dir = Path(__file__).resolve().parents[1]

xml_file = project_dir / "reports" / "junit_report.xml"
csv_file = project_dir / "reports" / "a2dp_test_report.csv"

tree = ET.parse(xml_file)
root = tree.getroot()

test_cases = root.iter("testcase")

with open(csv_file, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Test Case", "Result", "Duration", "Details"])

    for test in test_cases:
        result = "PASS"
        details = ""

        failure = test.find("failure")
        error = test.find("error")
        skipped = test.find("skipped")

        if failure is not None:
            result = "FAIL"
            details = failure.get("message", "")

        elif error is not None:
            result = "ERROR"
            details = error.get("message", "")

        elif skipped is not None:
            result = "SKIPPED"
            details = skipped.get("message", "")

        writer.writerow([
            test.get("name"),
            result,
            test.get("time"),
            details
        ])

print(f"CSV report generated: {csv_file}")
