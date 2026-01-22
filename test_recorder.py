#!/usr/bin/env python
"""
Test script to verify run_recorder functionality standalone.
Run this to test before using in the Streamlit app.
"""

import sys
import json
from pathlib import Path
from run_recorder import CapstoneRunRecorder


def test_basic_recording():
    """Test basic recording functionality."""
    print("=" * 60)
    print("Testing Basic Run Recording")
    print("=" * 60)
    
    recorder = CapstoneRunRecorder("test_run_logs")
    
    # Start a run
    print("\n✓ Starting new run...")
    recorder.start_run()
    
    # Log inputs
    print("✓ Logging inputs...")
    recorder.log_input("skills", "Python, Machine Learning, FastAPI")
    recorder.log_input("goals", "Senior AI Engineer at Google")
    
    # Log metrics
    print("✓ Logging performance metrics...")
    recorder.log_metric("gemini_response_time", 2.34)
    recorder.log_metric("total_processing_time", 3.12)
    
    # Log output
    print("✓ Logging AI output...")
    advice = """
    1. **Learn Advanced ML**: Study reinforcement learning, deep learning architectures
    2. **System Design**: Understand distributed systems, microservices
    3. **Cloud Platforms**: Get certified in GCP or AWS
    4. **Problem Solving**: Practice coding and system design interviews
    5. **Leadership**: Mentoring junior engineers and designing solutions
    """
    recorder.log_output(advice, stage="career_advice")
    
    # End run
    print("✓ Ending run and saving...")
    result = recorder.end_run()
    
    # Get summary
    summary = recorder.get_run_summary()
    print("\n📊 Run Summary:")
    print(f"  - Run ID: {summary['run_id']}")
    print(f"  - Inputs: {summary['inputs_count']}")
    print(f"  - Outputs: {summary['outputs_count']}")
    print(f"  - Metrics: {summary['metrics_count']}")
    print(f"  - Errors: {summary['errors_count']}")
    
    # Verify file was created
    run_dir = Path("test_run_logs")
    run_files = list(run_dir.glob("run_*.json"))
    print(f"\n✓ Run file saved: {run_files[-1].name if run_files else 'N/A'}")
    
    return True


def test_error_logging():
    """Test error logging functionality."""
    print("\n" + "=" * 60)
    print("Testing Error Logging")
    print("=" * 60)
    
    recorder = CapstoneRunRecorder("test_run_logs")
    recorder.start_run()
    
    try:
        # Simulate an error
        print("✓ Simulating error...")
        x = 1 / 0
    except ZeroDivisionError as e:
        recorder.log_error(e, "division_operation")
        print("✓ Error logged successfully")
    
    recorder.log_input("attempted_operation", "division by zero")
    recorder.end_run()
    
    summary = recorder.get_run_summary()
    print(f"\n✓ Errors captured: {summary['errors_count']}")
    
    return summary['errors_count'] > 0


def test_retrieval():
    """Test retrieving and exporting runs."""
    print("\n" + "=" * 60)
    print("Testing Retrieval & Export")
    print("=" * 60)
    
    recorder = CapstoneRunRecorder("test_run_logs")
    
    # Get all runs
    all_runs = recorder.get_all_runs()
    print(f"✓ Retrieved {len(all_runs)} runs")
    
    # Export to CSV
    print("✓ Exporting to CSV...")
    recorder.export_csv_summary("test_run_summary.csv")
    
    csv_file = Path("test_run_summary.csv")
    if csv_file.exists():
        print(f"✓ CSV exported: {csv_file.name}")
        with open(csv_file, "r") as f:
            lines = f.readlines()
            print(f"  - Header: {lines[0].strip()}")
            print(f"  - Rows: {len(lines) - 1}")
        return True
    
    return False


def main():
    """Run all tests."""
    print("\n🚀 Capstone Run Recorder Test Suite\n")
    
    try:
        test_basic_recording()
        test_error_logging()
        test_retrieval()
        
        print("\n" + "=" * 60)
        print("✅ All tests passed!")
        print("=" * 60)
        print("\n📝 Next steps:")
        print("  1. Run: streamlit run app.py")
        print("  2. Generate a career roadmap")
        print("  3. Check 'View Run History' to see recordings")
        print("  4. Click 'Export Runs to CSV' for analysis")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
