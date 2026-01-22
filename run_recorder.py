"""
Run Recorder for Capstone App
Logs all executions, inputs, outputs, and performance metrics.
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional


class CapstoneRunRecorder:
    """Records and manages capstone app execution runs."""
    
    def __init__(self, log_dir: str = "run_logs"):
        """Initialize the recorder with a log directory."""
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        self.current_run = None
        self.run_file = None
    
    def start_run(self) -> Dict[str, Any]:
        """Start a new run recording."""
        self.current_run = {
            "run_id": datetime.now().strftime("%Y%m%d_%H%M%S"),
            "timestamp_start": datetime.now().isoformat(),
            "inputs": {},
            "outputs": [],
            "metrics": {},
            "errors": []
        }
        self.run_file = self.log_dir / f"run_{self.current_run['run_id']}.json"
        return self.current_run
    
    def log_input(self, field_name: str, value: Any) -> None:
        """Log an input field."""
        if self.current_run is None:
            self.start_run()
        self.current_run["inputs"][field_name] = {
            "value": str(value),
            "type": type(value).__name__,
            "timestamp": datetime.now().isoformat()
        }
    
    def log_output(self, output: str, stage: str = "main") -> None:
        """Log an output/result."""
        if self.current_run is None:
            self.start_run()
        self.current_run["outputs"].append({
            "stage": stage,
            "content": output[:500],  # Limit to first 500 chars
            "full_content_length": len(output),
            "timestamp": datetime.now().isoformat()
        })
    
    def log_error(self, error: Exception, context: str = "") -> None:
        """Log an error that occurred."""
        if self.current_run is None:
            self.start_run()
        self.current_run["errors"].append({
            "type": type(error).__name__,
            "message": str(error),
            "context": context,
            "timestamp": datetime.now().isoformat()
        })
    
    def log_metric(self, metric_name: str, value: float) -> None:
        """Log a performance metric."""
        if self.current_run is None:
            self.start_run()
        self.current_run["metrics"][metric_name] = {
            "value": value,
            "timestamp": datetime.now().isoformat()
        }
    
    def end_run(self) -> Dict[str, Any]:
        """End the current run and save to file."""
        if self.current_run is None:
            return {}
        
        self.current_run["timestamp_end"] = datetime.now().isoformat()
        
        # Save to JSON file
        with open(self.run_file, "w") as f:
            json.dump(self.current_run, f, indent=2)
        
        return self.current_run
    
    def get_run_summary(self) -> Dict[str, Any]:
        """Get a summary of the current run."""
        if self.current_run is None:
            return {}
        
        return {
            "run_id": self.current_run["run_id"],
            "inputs_count": len(self.current_run["inputs"]),
            "outputs_count": len(self.current_run["outputs"]),
            "errors_count": len(self.current_run["errors"]),
            "metrics_count": len(self.current_run["metrics"])
        }
    
    def get_all_runs(self) -> list:
        """Get all recorded runs."""
        runs = []
        for run_file in sorted(self.log_dir.glob("run_*.json")):
            with open(run_file, "r") as f:
                runs.append(json.load(f))
        return runs
    
    def export_csv_summary(self, output_file: str = "run_summary.csv") -> None:
        """Export a CSV summary of all runs."""
        import csv
        
        runs = self.get_all_runs()
        if not runs:
            print("No runs to export.")
            return
        
        with open(output_file, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Run ID", "Start Time", "Inputs Count", "Outputs Count", "Errors Count"])
            for run in runs:
                writer.writerow([
                    run.get("run_id", ""),
                    run.get("timestamp_start", ""),
                    len(run.get("inputs", {})),
                    len(run.get("outputs", [])),
                    len(run.get("errors", []))
                ])
        print(f"Summary exported to {output_file}")


if __name__ == "__main__":
    # Example usage
    recorder = CapstoneRunRecorder()
    
    # Start a run
    recorder.start_run()
    
    # Log some inputs
    recorder.log_input("skills", "Python, Machine Learning, FastAPI")
    recorder.log_input("goals", "Senior AI Engineer")
    
    # Simulate processing
    recorder.log_metric("processing_time", 2.34)
    
    # Log output
    recorder.log_output("Recommended roadmap: Learn advanced ML, System Design, Cloud Platforms", stage="roadmap_generation")
    
    # End run and get summary
    recorder.end_run()
    summary = recorder.get_run_summary()
    print("Run Summary:", summary)
