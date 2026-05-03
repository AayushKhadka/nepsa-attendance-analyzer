# NepSA Attendance Analyzer

A data analysis project exploring attendance patterns across cultural events for the Nepalese Student Association (NepSA) at the Community College of Baltimore County (CCBC).

This project demonstrates an end-to-end data workflow: synthetic data generation, loading and cleaning with pandas, statistical analysis with NumPy, visualization with matplotlib, and querying with SQL (SQLite).

## Project Structure

- `data/sample_attendance.csv` — Synthetic attendance dataset (531 records)
- `notebooks/analysis.ipynb` — Main analysis notebook
- `generate_data.py` — Script that creates the synthetic dataset
- `requirements.txt` — Python dependencies
- `.gitignore`
- `README.md`

## Tech Stack

- **Python 3.9** — core language
- **pandas** — data loading, cleaning, grouping, cross-tabulation
- **NumPy** — statistical summaries (mean, median, std)
- **matplotlib** — bar charts, line charts, stacked bar charts
- **SQLite (via sqlite3)** — SQL queries over the dataset
- **Jupyter** — interactive analysis notebook

## Key Analyses

1. **Attendance per event** — identifies which cultural events drew the largest crowds.
2. **Attendance by major and year of study** — shows engagement patterns across CCBC majors.
3. **Cross-tabulation** of events by academic year to compare turnout demographics.
4. **Monthly aggregation** with SQL date functions to surface event-clustering effects.
5. **Top members by events attended** — finds the most engaged NepSA members per major.

## Visualizations

The notebook produces three charts:
- Bar chart of total attendance per event
- Line chart of attendance over the academic year (timeline)
- Stacked bar chart breaking attendance down by year of study

## Setup and Usage

Clone the repo and set up a virtual environment:

    git clone https://github.com/AayushKhadka/nepsa-attendance-analyzer.git
    cd nepsa-attendance-analyzer

    python3 -m venv venv
    source venv/bin/activate

    pip install -r requirements.txt

Generate the dataset and run the analysis:

    python3 generate_data.py
    jupyter notebook notebooks/analysis.ipynb

## About the Data

The dataset is synthetic — generated programmatically by `generate_data.py` to preserve student privacy. It uses `random.seed(42)` for reproducibility, so anyone running the script will get the same dataset. The analysis methodology applies identically to real attendance data.

## Author

**Ayush Khadka**

Computer Science student, Community College of Baltimore County

Event Manager, Nepalese Student Association (NepSA)

GitHub: https://github.com/AayushKhadka

Maryland, USA