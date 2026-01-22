#!/usr/bin/env python
"""
CAPSTONE RUN RECORDING CHEAT SHEET
Quick reference guide for recording and analyzing capstone app runs.
"""

# ============================================================================
# 1. START THE APP WITH AUTO-RECORDING
# ============================================================================

# Terminal Command:
# cd capstone && streamlit run app.py

# That's it! The recorder is already integrated.


# ============================================================================
# 2. MANUAL USAGE (if needed)
# ============================================================================

from run_recorder import CapstoneRunRecorder

# Create recorder instance
recorder = CapstoneRunRecorder()

# Start a new run
recorder.start_run()

# Log user inputs
recorder.log_input("skills", "Python, ML, FastAPI")
recorder.log_input("goals", "Lead ML Engineer")

# Log metrics
recorder.log_metric("processing_time", 2.45)
recorder.log_metric("api_calls", 1)

# Log AI output
advice = "1. Learn System Design\n2. Master Distributed Systems"
recorder.log_output(advice, stage="career_advice")

# Handle errors
try:
    risky_operation()
except Exception as e:
    recorder.log_error(e, "risky_operation context")

# End and save
recorder.end_run()

# Get summary
summary = recorder.get_run_summary()
print(f"Recorded: {summary}")


# ============================================================================
# 3. RETRIEVE & ANALYZE RUNS
# ============================================================================

from analyze_runs import RunAnalyzer

analyzer = RunAnalyzer()
analyzer.print_report()

# Output shows:
# - Total runs, inputs, outputs, errors
# - Response time statistics
# - Top skills and goals mentioned
# - Error summary
# - Run timeline


# ============================================================================
# 4. EXPORT TO CSV
# ============================================================================

recorder.export_csv_summary("my_runs.csv")
# Creates: my_runs.csv with columns:
# Run ID | Start Time | Inputs Count | Outputs Count | Errors Count


# ============================================================================
# 5. VIEW LOGS DIRECTLY
# ============================================================================

import json
from pathlib import Path

# Load a specific run
run_file = Path("run_logs/run_20260122_160034.json")
with open(run_file) as f:
    run = json.load(f)

# Access data
print(run["inputs"]["skills"]["value"])
print(run["metrics"]["gemini_response_time"]["value"])
print(run["outputs"][0]["content"])


# ============================================================================
# 6. COMMON OPERATIONS
# ============================================================================

# Get all runs as list of dicts
all_runs = recorder.get_all_runs()
print(f"Total runs: {len(all_runs)}")

# Get run IDs
run_ids = [r["run_id"] for r in all_runs]

# Find runs with errors
error_runs = [r for r in all_runs if r["errors"]]
print(f"Runs with errors: {len(error_runs)}")

# Calculate average response time
response_times = [
    r["metrics"]["gemini_response_time"]["value"]
    for r in all_runs
    if "gemini_response_time" in r.get("metrics", {})
]
avg_time = sum(response_times) / len(response_times)
print(f"Average response time: {avg_time:.2f}s")

# Get all skills mentioned
all_skills = []
for run in all_runs:
    if "skills" in run["inputs"]:
        skills = run["inputs"]["skills"]["value"].split(",")
        all_skills.extend([s.strip() for s in skills])

from collections import Counter
skill_counts = Counter(all_skills)
print(f"Most common skills: {skill_counts.most_common(5)}")


# ============================================================================
# 7. FILE STRUCTURE
# ============================================================================

"""
capstone/
├── app.py                    (updated with recorder)
├── run_recorder.py           (core recorder class)
├── test_recorder.py          (unit tests)
├── analyze_runs.py           (analysis tool)
├── RUN_RECORDER_README.md    (detailed docs)
├── SETUP_RECORDING.md        (setup guide)
├── run_logs/                 (auto-created, stores JSON logs)
│   ├── run_20260122_160034.json
│   ├── run_20260122_160145.json
│   └── run_20260122_160256.json
└── *.csv                     (exported summaries)
"""


# ============================================================================
# 8. QUICK COMMANDS
# ============================================================================

"""
START APP:
  cd capstone && streamlit run app.py

RUN TESTS:
  cd capstone && python test_recorder.py

ANALYZE RUNS:
  cd capstone && python analyze_runs.py

EXPORT TO CSV:
  (from Streamlit UI or from code with recorder.export_csv_summary())

DELETE OLD LOGS:
  rm capstone/run_logs/run_*.json

VIEW LATEST LOG:
  cat capstone/run_logs/run_*.json | tail -1 | python -m json.tool
"""


# ============================================================================
# 9. TROUBLESHOOTING
# ============================================================================

"""
ISSUE: No runs recorded
FIX: Make sure you're clicking "Generate Roadmap" in the Streamlit UI

ISSUE: run_logs directory missing
FIX: Create it: mkdir run_logs
(or it auto-creates on first run)

ISSUE: CSV not exporting
FIX: Check file permissions in capstone/ directory

ISSUE: Want fresh start
FIX: Delete run_logs: rm -r capstone/run_logs
"""


if __name__ == "__main__":
    print(__doc__)
