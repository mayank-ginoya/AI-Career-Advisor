# Capstone Run Recording System

## 📋 Overview

A complete run recording system for the Capstone AI Career Advisor app that logs:
- ✅ User inputs (skills, career goals)
- ✅ AI-generated outputs (career roadmaps)
- ✅ Performance metrics (API response times)
- ✅ Errors and exceptions
- ✅ Execution timestamps

---

## 🚀 Quick Start

### 1. **Run the Capstone App**
```powershell
cd capstone
streamlit run app.py
```

### 2. **Generate a Career Roadmap**
- Enter your skills (e.g., "Python, Machine Learning, FastAPI")
- Enter your dream role (e.g., "Senior AI Engineer")
- Click "Generate Roadmap"
- ✅ Run is automatically recorded!

### 3. **View Run History**
- Check the **"📊 View Run History"** checkbox
- Expand any run to see:
  - Input skills and goals
  - Generated advice preview
  - Response time metrics
  - Any errors (if they occurred)

### 4. **Export to CSV**
- Click **"📥 Export Runs to CSV"**
- File saves as `capstone_run_summary.csv`
- Use for further analysis in Excel/pandas

---

## 📁 Files Created

| File | Purpose |
|------|---------|
| `run_recorder.py` | Core recorder class with all logging methods |
| `app.py` (updated) | Integrated recorder with auto-logging |
| `test_recorder.py` | Test suite to verify functionality |
| `analyze_runs.py` | Extract insights from recorded runs |
| `RUN_RECORDER_README.md` | Detailed documentation |
| `run_logs/` | Directory storing JSON logs of each run |

---

## 📊 Data Captured Per Run

Each run generates a JSON file with this structure:

```json
{
  "run_id": "20260122_160034",
  "timestamp_start": "2026-01-22T16:00:34.123456",
  "timestamp_end": "2026-01-22T16:00:36.654321",
  "inputs": {
    "skills": {
      "value": "Python, Machine Learning",
      "type": "str",
      "timestamp": "2026-01-22T16:00:34.234567"
    },
    "goals": {
      "value": "Senior AI Engineer",
      "type": "str",
      "timestamp": "2026-01-22T16:00:34.345678"
    }
  },
  "outputs": [
    {
      "stage": "career_advice",
      "content": "1. Learn Advanced ML...",
      "full_content_length": 512,
      "timestamp": "2026-01-22T16:00:36.456789"
    }
  ],
  "metrics": {
    "gemini_response_time": {
      "value": 2.34,
      "timestamp": "2026-01-22T16:00:36.567890"
    }
  },
  "errors": []
}
```

---

## 🔧 API Reference

### CapstoneRunRecorder Class

```python
from run_recorder import CapstoneRunRecorder

recorder = CapstoneRunRecorder()

# Start/End runs
recorder.start_run()                           # Begin recording
recorder.end_run()                             # Save and finalize

# Log data
recorder.log_input(field_name, value)         # Log user inputs
recorder.log_output(text, stage="main")       # Log AI outputs
recorder.log_metric(name, value)              # Log metrics (floats)
recorder.log_error(exception, context)        # Log exceptions

# Retrieve data
recorder.get_run_summary()                    # Get counts
recorder.get_all_runs()                       # Get all run objects
recorder.export_csv_summary("file.csv")       # Export to CSV
```

---

## 📈 Analysis Tools

### Test the Recorder
```powershell
python test_recorder.py
```

Output:
- ✅ Basic run recording
- ✅ Error handling
- ✅ CSV export
- ✅ Run retrieval

### Analyze Recorded Runs
```powershell
python analyze_runs.py
```

Shows:
- Total runs, inputs, outputs, errors
- Average/min/max response times
- Top skills mentioned
- Top career goals
- Error summary
- Run timeline

---

## 💾 Viewing Logs

### Live in Streamlit
1. Run app: `streamlit run app.py`
2. Check "📊 View Run History"
3. View last 5 runs with details

### From File System
All logs stored in `capstone/run_logs/`:
```
run_logs/
  ├── run_20260122_160034.json
  ├── run_20260122_160145.json
  └── run_20260122_160256.json
```

### Export Summary
From Streamlit UI → Click "📥 Export Runs to CSV"

Results in: `capstone_run_summary.csv`
```
Run ID,Start Time,Inputs Count,Outputs Count,Errors Count
20260122_160034,2026-01-22T16:00:34.123456,2,1,0
```

---

## 🎯 Use Cases

1. **Track Performance** — Monitor API response times over time
2. **Analyze Patterns** — What skill combinations are most popular?
3. **Debug Issues** — See exactly what inputs caused errors
4. **User Behavior** — Understand which career roles users target
5. **Quality Metrics** — Ensure consistent AI response quality
6. **Audit Trail** — Complete record of all app interactions

---

## ✨ Key Features

✅ **Automatic Recording** — Zero-config, works in background  
✅ **Structured Data** — JSON format for easy analysis  
✅ **Error Handling** — Captures exceptions without crashing app  
✅ **CSV Export** — One-click data export  
✅ **Session State** — Uses Streamlit session for persistence  
✅ **Timestamps** — Every event is timestamped  
✅ **Type Tracking** — Logs data types for validation  

---

## 📝 Example Workflow

```python
# In app.py (already integrated):
recorder = st.session_state['recorder']

# When user generates roadmap:
recorder.start_run()
recorder.log_input("skills", user_skills)
recorder.log_input("goals", user_goals)

# Call AI
start = time.time()
advice = get_career_advice(user_skills, user_goals)
response_time = time.time() - start

# Log results
recorder.log_output(advice, stage="career_advice")
recorder.log_metric("gemini_response_time", response_time)

# End
recorder.end_run()  # Saves to JSON
```

---

## 🚀 Next Steps

1. **Run the app:** `streamlit run app.py`
2. **Generate some roadmaps** to populate run_logs/
3. **View history** with the "📊 View Run History" checkbox
4. **Export data** and analyze in pandas/Excel
5. **Monitor performance** across multiple runs

---

## 🐛 Troubleshooting

**Q: No logs appearing?**  
A: Check that `run_logs/` directory exists. Logs only appear after clicking "Generate Roadmap".

**Q: CSV export not working?**  
A: Ensure you have write permissions in the capstone/ directory.

**Q: Want to delete old logs?**  
A: Simply delete files from `capstone/run_logs/` (they're just JSON files).

**Q: How to analyze logs programmatically?**  
A: Use `run_recorder.get_all_runs()` to load all JSON data into Python.

---

## 📚 Files Modified

- ✏️ **app.py** — Added recorder initialization and logging calls
- ✨ **run_recorder.py** — New core recorder class
- ✨ **test_recorder.py** — New test suite
- ✨ **analyze_runs.py** — New analysis tool
- ✨ **RUN_RECORDER_README.md** — New detailed docs

---

**Happy tracking! 🚀**
