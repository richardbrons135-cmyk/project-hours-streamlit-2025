# Project Hours Report 2025

Python tool for calculating monthly project hours from an Excel file (2025).

## Repository Name
project-hours-report-2025

## Features

- Reads Excel file (.xlsx)
- Calculates total hours per project per month
- Generates summary report
- Exports result to Excel

## Project Structure

project-hours-report-2025/
│
├── main.py
├── requirements.txt
├── README.md
├── data/
│   └── 2025.xlsx
└── output/
    └── monthly_report.xlsx

## Excel File Requirements

Required columns:
- Date
- Project
- Hours

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Place your Excel file inside the data/ folder.

3. Run:
   python main.py
