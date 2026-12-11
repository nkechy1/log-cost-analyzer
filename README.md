
# Log & Cost Analyzer

## Project Description

This is an advanced Python project that analyzes application logs and billing records.

It identifies noisy services, counts errors and warnings, calculates team expenditure, and flags teams that exceed their budgets.

## Features

- Reads application log files.
- Skips malformed log entries.
- Counts ERROR and WARNING messages by service.
- Calculates total cost and budget for each team.
- Identifies teams over budget.
- Displays results using tabulate.
- Generates report.json and report.csv.
- Finds the busiest minute in the log.

## Requirements

- Python 3.10 or newer.
- tabulate.

## Installation

Create a virtual environment:

python -m venv .venv

Activate it on Windows:

.venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

## How to Run

python main.py app.log billing.csv

## Files

- parsers.py: Reads log and billing files.
- report.py: Performs calculations.
- main.py: Runs the application.
- app.log: Log input.
- billing.csv: Billing input.
- report.json: Generated JSON report.
- report.csv: Generated CSV report.
