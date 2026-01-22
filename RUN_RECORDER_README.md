# Capstone Run Recorder

A comprehensive logging system that records all runs of the Capstone AI Career Advisor app.

## Features

✅ **Automatic Run Recording** — Every AI response is logged with timestamps  
✅ **Input/Output Tracking** — Captures skills, goals, and generated advice  
✅ **Performance Metrics** — Records API response times  
✅ **Error Logging** — Captures and logs any errors during execution  
✅ **Run History** — View past runs in the Streamlit UI  
✅ **CSV Export** — Export run summaries for analysis  

## How It Works

1. **run_recorder.py** — Core recording engine with logging functions
2. **app.py** — Integrated with Streamlit to auto-record runs
3. **run_logs/** — Directory storing JSON files for each run

## Usage

### In the Streamlit App

Run the capstone app and click **"Generate Roadmap"**:

```bash
cd capstone
streamlit run app.py
```

Each generation automatically records:
- Input skills and goals
- AI-generated advice
- Processing time
- Timestamp

### View Run History

1. Check the **"📊 View Run History"** checkbox
2. Expand any run to see details
3. Click **"📥 Export Runs to CSV"** to download

### Manual Recording (Standalone)

```python
from run_recorder import CapstoneRunRecorder

recorder = CapstoneRunRecorder()
recorder.start_run()
recorder.log_input("skills", "Python, ML, FastAPI")
recorder.log_input("goals", "Senior AI Engineer")
recorder.log_output("Your roadmap: Learn System Design...", stage="advice")
recorder.log_metric("response_time", 2.45)
recorder.end_run()

# Get summary
summary = recorder.get_run_summary()
print(summary)
```

## Log File Structure

Each run is saved as `run_logs/run_YYYYMMDD_HHMMSS.json`:

```json
{
  "run_id": "20260122_143022",
  "timestamp_start": "2026-01-22T14:30:22.123456",
  "timestamp_end": "2026-01-22T14:30:24.654321",
  "inputs": {
    "skills": {
      "value": "Python, Machine Learning",
      "type": "str",
      "timestamp": "2026-01-22T14:30:22.234567"
    }
  },
  "outputs": [
    {
      "stage": "career_advice",
      "content": "Recommended roadmap: Learn advanced ML...",
      "full_content_length": 512,
      "timestamp": "2026-01-22T14:30:24.567890"
    }
  ],
  "metrics": {
    "gemini_response_time": {
      "value": 2.45,
      "timestamp": "2026-01-22T14:30:24.456789"
    }
  },
  "errors": []
}
```

## API Reference

### CapstoneRunRecorder

**Methods:**

- `start_run()` — Begin recording a new run
- `log_input(field_name, value)` — Record user input
- `log_output(output, stage)` — Record AI response
- `log_metric(name, value)` — Record performance metrics
- `log_error(exception, context)` — Record errors
- `end_run()` — Save run to JSON file
- `get_run_summary()` — Get counts of inputs/outputs/errors
- `get_all_runs()` — Retrieve all saved runs
- `export_csv_summary(output_file)` — Export runs to CSV

## Viewing Logs

All logs are stored in `capstone/run_logs/` as JSON files.

To view the latest run:

```powershell
# PowerShell
Get-Content capstone/run_logs/run_*.json | tail -1
```

To export all runs to CSV from Streamlit UI:
1. Check "📊 View Run History"
2. Click "📥 Export Runs to CSV"
3. File saves as `capstone_run_summary.csv`

## Next Steps

- Monitor performance over multiple runs
- Analyze which skill combinations take longer
- Track improvement in AI response quality
- Export data for further analysis in pandas/matplotlib
