# Expense Tracker & Data Analysis

A beginner-friendly Python portfolio project for recording and analyzing structured expense data.

## Features
- CSV-based expense dataset
- Python CSV processing without external dependencies
- Pandas analysis script
- Category-wise totals
- Monthly totals
- Average and largest expense
- Generated CSV reports

## Technologies
- Python 3.10+
- Pandas
- CSV
- Excel-compatible CSV reports

## Folder Structure
```text
expense-tracker-data-analysis/
├── data/
│   └── expenses.csv
├── reports/
│   └── .gitkeep
├── src/
│   ├── main.py
│   └── pandas_analysis.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Requirements
- Python 3.10 or newer
- pip

## Run
From this project directory:

```bash
python -m pip install -r requirements.txt
python src/main.py
python src/pandas_analysis.py
```

`main.py` uses only the Python standard library. `pandas_analysis.py` uses Pandas for data cleaning and grouping.

## Expected Analysis
The project calculates:
- Total expenses
- Average expense
- Category-wise expense totals
- Monthly expense totals
- Largest expense

The generated report files are saved in `reports/`.

## Excel
The CSV files can be opened directly in Microsoft Excel for additional sorting, filtering, Pivot Tables, and charts.

## Resume Description
**Expense Tracker & Data Analysis | Python, Pandas, Excel**
- Developed a Python-based expense tracker for recording and analyzing expenses.
- Used Pandas to clean, organize, and analyze structured data.
- Calculated total and category-wise expenses and identified spending patterns.
- Exported and reviewed analysis results using Excel-compatible CSV reports.

## Future Enhancements
- Add an interactive menu
- Add a graphical dashboard
- Add budget alerts
- Add monthly Excel workbook export
