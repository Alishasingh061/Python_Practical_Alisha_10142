# Name: Alisha
# Roll Number: 10142
# Unit: 4
# Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict

CSV_FILE = "students.csv"
THRESHOLD = 60

# ---------- 1. Create the sample CSV ----------
rows = [
    (1, "Aarav", "CSE", 82, "Pass"), (2, "Diya", "ECE", 74, "Pass"),
    (3, "Kabir", "CSE", 55, "Fail"), (4, "Isha", "ME", 91, "Pass"),
    (5, "Rohan", "ECE", 48, "Fail"), (6, "Sneha", "CSE", 67, "Pass"),
    (7, "Vivek", "ME", 59, "Fail"), (8, "Meera", "IT", 88, "Pass"),
    (9, "Arjun", "IT", 72, "Pass"), (10, "Tanya", "ME", 63, "Pass"),
    (11, "Nikhil", "ECE", 79, "Pass"), (12, "Pooja", "IT", 45, "Fail"),
]
with open(CSV_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(rows)

# ---------- 2. Read it back ----------
with open(CSV_FILE, newline="") as f:
    records = list(csv.DictReader(f))
for r in records:
    r["ID"], r["Score"] = int(r["ID"]), float(r["Score"])

# ---------- 3. Summary statistics ----------
scores = [r["Score"] for r in records]
groups = defaultdict(list)
for r in records:
    groups[r["Branch"]].append(r["Score"])

print("Overall: count={}, mean={:.2f}, min={}, max={}".format(
    len(scores), statistics.mean(scores), min(scores), max(scores)))
print("\nPer-branch summary:")
for branch, vals in sorted(groups.items()):
    print(f"  {branch:<4} count={len(vals)} mean={statistics.mean(vals):.2f} min={min(vals)} max={max(vals)}")

# ---------- 4. Filter ----------
filtered = [r for r in records if r["Score"] >= THRESHOLD]
print(f"\n{len(filtered)} records have Score >= {THRESHOLD}")

# ---------- 5. Export JSON ----------
with open("output.json", "w") as f:
    json.dump({"threshold": THRESHOLD, "students": filtered}, f, indent=4)

# ---------- 6. Export XML ----------
root = ET.Element("students", threshold=str(THRESHOLD))
for r in filtered:
    s = ET.SubElement(root, "student", id=str(r["ID"]))
    for key in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(s, key.lower()).text = str(r[key])
ET.indent(root)
ET.ElementTree(root).write("output.xml", encoding="utf-8", xml_declaration=True)

# ---------- 7. Export styled HTML ----------
html = ["<!DOCTYPE html><html><head><meta charset='utf-8'><title>Student Report</title><style>",
        "body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:70%}",
        "th{background:#4a6fa5;color:#fff}th,td{border:1px solid #ccc;padding:8px;text-align:center}",
        "tr:nth-child(even){background:#f2f6fc}</style></head><body>",
        f"<h2>Students with Score &ge; {THRESHOLD}</h2><table>",
        "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"]
for r in filtered:
    html.append(f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
                f"<td>{r['Score']:.0f}</td><td>{r['Status']}</td></tr>")
html.append("</table></body></html>")
with open("report.html", "w") as f:
    f.write("\n".join(html))

print("Exported: output.json, output.xml, report.html")
