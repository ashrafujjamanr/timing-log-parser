import csv
import os

INPUT_FILE = "timing_report.txt"
OUTPUT_DIR = "output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "timing_summary.csv")

paths = []
path = {}

with open(INPUT_FILE, "r") as f:
    for line in f:
        line = line.strip()

        if line.startswith("Startpoint:"):
            path["startpoint"] = line.split(":")[1].strip()

        elif line.startswith("Endpoint:"):
            path["endpoint"] = line.split(":")[1].strip()

        elif line.startswith("Slack:"):
            value = line.split(":")[1].strip().replace(" ns", "")
            path["slack"] = float(value)

        elif line.startswith("Path Delay:"):
            value = line.split(":")[1].strip().replace(" ns", "")
            path["path_delay"] = float(value)

        elif line.startswith("Clock:"):
            path["clock"] = line.split(":")[1].strip()

        elif line == "":
            if path:
                paths.append(path)
                path = {}

# Add final block if file does not end with blank line
if path:
    paths.append(path)

# Sort by slack (worst first)
paths.sort(key=lambda x: x["slack"])

# Create output directory if missing
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Write CSV summary
with open(OUTPUT_FILE, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Clock", "Startpoint", "Endpoint", "Slack(ns)", "Path Delay(ns)"])
    for p in paths:
        writer.writerow([p["clock"], p["startpoint"], p["endpoint"], p["slack"], p["path_delay"]])

print("\nTiming Summary (sorted by worst slack):\n")
print("{:<10} {:<12} {:<12} {:<10} {:<10}".format(
    "Clock", "Startpoint", "Endpoint", "Slack", "Path"
))

for p in paths:
    mark = " <-- VIOLATION" if p["slack"] < 0 else ""
    print("{:<10} {:<12} {:<12} {:<10} {:<10}{}".format(
        p["clock"], p["startpoint"], p["endpoint"], p["slack"], p["path_delay"], mark
    ))

print(f"\nCSV saved to: {OUTPUT_FILE}")
