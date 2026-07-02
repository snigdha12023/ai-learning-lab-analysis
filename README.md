# AI Learning Lab — Student Performance Analysis

A data cleaning and analysis pipeline built with **Pandas**, **NumPy**, **Matplotlib**, and **SQLite**, applied to a student learning-activity dataset. The project takes a raw, messy CSV through exploration, cleaning, analysis, visualization, and SQL querying.

## Project Overview

An academic team collects student data (assignment scores, quiz scores, attendance, study hours, feedback ratings) from an AI learning lab. The raw data contains common real-world issues — missing values, inconsistent casing, extra whitespace, and out-of-range scores. This project cleans that data and turns it into actionable insights: performance categorization, topic-wise and batch-wise trends, and visual reports.

## What This Project Does

| Step | Description |
|---|---|
| **1. Explore** | Load the raw dataset and inspect its shape, structure, and data quality issues |
| **2. Clean** | Standardize text formatting, fix invalid values, handle missing data, remove duplicates |
| **3. Analyze** | Compute total scores, classify students into performance levels, generate group-wise statistics |
| **4. Visualize** | Produce bar, pie, and line charts; export a JSON summary report |
| **5. Query (Bonus)** | Load the cleaned data into SQLite and run SQL queries for the same insights |

## Folder Structure

```
ai-learning-lab-analysis/
├── data/
│   ├── ai_learning_lab.csv          # raw input dataset
│   └── cleaned_ai_learning_lab.csv  # output of Task 2
├── scripts/
│   ├── task1_load_explore.py
│   ├── task2_clean_data.py
│   ├── task3_analyze_data.py
│   ├── task4_visual_report.py
│   └── bonus_sql_analysis.py
├── outputs/
│   ├── charts/
│   │   ├── topic_score_chart.png
│   │   ├── performance_level_chart.png
│   │   ├── attendance_chart.png
│   │   └── study_hours_chart.png
│   └── reports/
│       └── learning_summary.json
├── requirements.txt
├── .gitignore
└── README.md
```

## Key Skills Demonstrated

- Data cleaning: whitespace stripping, case normalization, invalid-value handling
- Missing-value imputation (mean/median strategies)
- Feature engineering (`total_score`, `performance_level` via `np.select`)
- Group-wise aggregation with `groupby()`
- Data visualization with Matplotlib (bar, pie, line charts)
- Exporting structured summaries to JSON
- Relational querying with SQLite and `pandas.read_sql_query`

## How to Run

1. Clone the repository and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Place the raw dataset in `data/ai_learning_lab.csv`.
3. Run the scripts in order from inside the `scripts/` folder:
   ```bash
   cd scripts
   python task1_load_explore.py
   python task2_clean_data.py
   python task3_analyze_data.py
   python task4_visual_report.py
   python bonus_sql_analysis.py   # optional
   ```
4. Check `outputs/charts/` for the generated PNG charts and `outputs/reports/learning_summary.json` for the summary.

## Sample Insight

The `performance_level` column buckets students by combined assignment + quiz score:

| Total Score | Level |
|---|---|
| 160+ | Excellent |
| 120–159 | Good |
| 80–119 | Average |
| Below 80 | Needs Support |

This makes it easy to flag students who may need extra help, and to compare performance across topics and batches.

## Tech Stack

`Python` · `Pandas` · `NumPy` · `Matplotlib` · `SQLite`

## Author

Snigdha — ECE graduate transitioning into software/data roles.
[LinkedIn](#) · [Email](#)

---
*This project was completed as part of a data analysis coursework module and extended with cleanup, documentation, and structure for portfolio presentation.*
