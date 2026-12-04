#!/usr/bin/env python3
"""
Master Pipeline Runner
======================
Executes all 8 stages of the Ethical AI Use in Bangladeshi Software Production
Systems research analysis pipeline end-to-end from the unmodified raw CSV files.

Usage:
    python3 run_pipeline.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
STAGES = [
    "src/01_inspect_data.py",
    "src/02_clean_data.py",
    "src/03_survey_analysis.py",
    "src/04_interview_analysis.py",
    "src/05_mixed_methods.py",
    "src/06_visualizations.py",
    "src/07_research_questions.py",
    "src/08_generate_report.py",
]


def main() -> None:
    print("=" * 72)
    print("Ethical AI Use in Bangladeshi Software Production Systems — Pipeline")
    print("=" * 72)
    for script in STAGES:
        script_path = ROOT / script
        print(f"\n>>> Running {script} ...")
        res = subprocess.run([sys.executable, str(script_path)], cwd=str(ROOT), check=False)
        if res.returncode != 0:
            print(f"ERROR: {script} exited with code {res.returncode}")
            sys.exit(res.returncode)
    print("\n" + "=" * 72)
    print("All 8 pipeline stages completed successfully.")
    print("=" * 72)


if __name__ == "__main__":
    main()
