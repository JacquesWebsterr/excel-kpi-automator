# Operational Data Cleaner & KPI Report Generator

A lightweight Python pipeline built to automate routine spreadsheet cleanup, anomaly detection, and management summary generation from raw operational logs.

## What It Solves
Manual preparation of weekly operational reports in Excel often involves fixing duplicate entries, handling missing values, and spotting abnormal downtime or output drops by hand. This script automates the validation and aggregation steps.

## Features
- **Data Cleaning:** Removes duplicate records, standardizes column formatting, and flags missing critical values.
- **KPI Calculation:** Aggregates total output, downtime hours, and efficiency rates by shift or unit.
- **Anomaly Detection:** Automatically highlights records where downtime exceeds defined thresholds.
- **Automated Export:** Outputs a clean, formatted summary report ready for management review.

## Tech Stack
- Python 3.10+
- `pandas` / `openpyxl`

## Quick Start
```bash
pip install pandas openpyxl
python clean_and_report.py
```
