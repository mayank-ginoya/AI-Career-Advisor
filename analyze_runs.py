#!/usr/bin/env python
"""
Analyzer script to extract insights from recorded capstone runs.
Usage: python analyze_runs.py
"""

import json
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any
import statistics


class RunAnalyzer:
    """Analyze capstone run logs."""
    
    def __init__(self, log_dir: str = "run_logs"):
        self.log_dir = Path(log_dir)
        self.runs = []
        self._load_runs()
    
    def _load_runs(self):
        """Load all run files from log directory."""
        if not self.log_dir.exists():
            print(f"⚠️  Log directory '{self.log_dir}' not found.")
            return
        
        for run_file in sorted(self.log_dir.glob("run_*.json")):
            with open(run_file, "r") as f:
                self.runs.append(json.load(f))
        
        print(f"📂 Loaded {len(self.runs)} runs from {self.log_dir}/")
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get overall statistics."""
        if not self.runs:
            return {"total_runs": 0}
        
        response_times = []
        for run in self.runs:
            if "metrics" in run and "gemini_response_time" in run["metrics"]:
                response_times.append(run["metrics"]["gemini_response_time"]["value"])
        
        stats = {
            "total_runs": len(self.runs),
            "total_inputs": sum(len(r.get("inputs", {})) for r in self.runs),
            "total_outputs": sum(len(r.get("outputs", [])) for r in self.runs),
            "total_errors": sum(len(r.get("errors", [])) for r in self.runs),
            "avg_response_time": round(statistics.mean(response_times), 3) if response_times else 0,
            "min_response_time": round(min(response_times), 3) if response_times else 0,
            "max_response_time": round(max(response_times), 3) if response_times else 0,
        }
        
        return stats
    
    def get_top_skills(self) -> Dict[str, int]:
        """Extract and count frequently mentioned skills."""
        skills_count = {}
        for run in self.runs:
            if "skills" in run.get("inputs", {}):
                skills_str = run["inputs"]["skills"]["value"]
                for skill in skills_str.split(","):
                    skill = skill.strip().lower()
                    skills_count[skill] = skills_count.get(skill, 0) + 1
        
        return dict(sorted(skills_count.items(), key=lambda x: x[1], reverse=True))
    
    def get_top_goals(self) -> Dict[str, int]:
        """Extract and count frequently mentioned career goals."""
        goals_count = {}
        for run in self.runs:
            if "goals" in run.get("inputs", {}):
                goal = run["inputs"]["goals"]["value"].strip().lower()
                goals_count[goal] = goals_count.get(goal, 0) + 1
        
        return dict(sorted(goals_count.items(), key=lambda x: x[1], reverse=True))
    
    def get_error_summary(self) -> Dict[str, int]:
        """Get summary of errors."""
        error_types = {}
        for run in self.runs:
            for error in run.get("errors", []):
                error_type = error.get("type", "Unknown")
                error_types[error_type] = error_types.get(error_type, 0) + 1
        
        return error_types
    
    def print_report(self):
        """Print a formatted analysis report."""
        print("\n" + "=" * 70)
        print("📊 CAPSTONE RUN ANALYSIS REPORT")
        print("=" * 70)
        
        if not self.runs:
            print("❌ No runs found. Run the capstone app and generate roadmaps first!")
            return
        
        # Overall Statistics
        stats = self.get_statistics()
        print("\n📈 OVERALL STATISTICS")
        print(f"  • Total Runs: {stats['total_runs']}")
        print(f"  • Total Inputs: {stats['total_inputs']}")
        print(f"  • Total Outputs: {stats['total_outputs']}")
        print(f"  • Total Errors: {stats['total_errors']}")
        print(f"  • Avg Response Time: {stats['avg_response_time']:.3f}s")
        print(f"  • Min Response Time: {stats['min_response_time']:.3f}s")
        print(f"  • Max Response Time: {stats['max_response_time']:.3f}s")
        
        # Top Skills
        skills = self.get_top_skills()
        if skills:
            print("\n🛠️  TOP SKILLS MENTIONED")
            for skill, count in list(skills.items())[:5]:
                print(f"  • {skill.title()}: {count}x")
        
        # Top Goals
        goals = self.get_top_goals()
        if goals:
            print("\n🎯 TOP CAREER GOALS")
            for goal, count in list(goals.items())[:5]:
                print(f"  • {goal.title()}: {count}x")
        
        # Error Summary
        errors = self.get_error_summary()
        if errors:
            print("\n⚠️  ERROR SUMMARY")
            for error_type, count in errors.items():
                print(f"  • {error_type}: {count}x")
        else:
            print("\n✅ No errors detected!")
        
        # Timeline
        print("\n📅 RUN TIMELINE")
        for i, run in enumerate(self.runs[-5:], 1):  # Last 5 runs
            timestamp = run.get("timestamp_start", "N/A")
            errors = len(run.get("errors", []))
            status = "❌" if errors else "✅"
            print(f"  {status} Run {i}: {timestamp[:19]}")
        
        print("\n" + "=" * 70)


def main():
    """Run the analyzer."""
    analyzer = RunAnalyzer()
    analyzer.print_report()
    
    # Save report to file
    report_file = Path("run_analysis_report.txt")
    print(f"\n💾 Report saved to: {report_file}")


if __name__ == "__main__":
    main()
