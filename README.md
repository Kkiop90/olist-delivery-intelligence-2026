# Olist Delivery Intelligence

Delivery performance and customer satisfaction analysis using the Brazilian E-Commerce Public Dataset by Olist.

## Project structure

```text
olist_delivery_intelligence/
├── Data/
│   ├── raw/                 # Original CSV source files
│   └── processed/           # Generated analysis datasets
├── Notebooks/               # Numbered analysis scripts
├── PowerBI/                 # Power BI report
├── Reports/                 # Written analysis and dashboard image
├── src/                     # Reusable Python code
├── .venv/                   # Local virtual environment (not committed)
├── requirements.txt
└── README.md
```

## Set up the environment (Windows PowerShell)

Use Python 3.12, which is compatible with the pinned Pandas version:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

In VS Code, select the project interpreter at `.venv\Scripts\python.exe`. If PowerShell blocks activation, run commands using `\.venv\Scripts\python.exe` directly.

## Run the analysis

Run commands from the project root so output and input paths resolve consistently:

```powershell
python 01_load_all_datasets.py
python Notebooks\01_load_all_datasets.py
python Notebooks\02_data_quality_check.py
python Notebooks\03_customer_analysis.py
python Notebooks\04_orders_analysis.py
python Notebooks\05_delivery_vs_satisfaction.py
```

The final script writes `Data/processed/delivery_satisfaction_analysis.csv`. Keep the original CSV files in `Data/raw/`.

## Analysis

The scripts inspect source data quality, customer repeat purchases, order status, delivery delays, and review scores. The prepared order-level dataset includes delivery delay, delivery category, average rating, and review count. Import that CSV into the Power BI report in `PowerBI/`.

The current analysis reports 96,476 orders with valid delivery timing, including 6,535 late deliveries (6.77%). The average rating is 2.27 for late deliveries and 4.29 for early or on-time deliveries. This is an association and does not establish that delay alone caused lower ratings.
