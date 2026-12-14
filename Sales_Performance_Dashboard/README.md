# Sales Performance Dashboard

A second-year B.Tech Data Analyst project demonstrating a complete retail sales analytics workflow using Python, Oracle SQL and Power BI. **The included data is synthetic and is for learning/demo purposes only.**

## Objectives
- Clean and validate raw transaction data.
- Explore sales, products, categories, regions, customers and discounts.
- Store and query analytics data using an Oracle star schema.
- Present KPIs and trends in a three-page Power BI report.

## Tech stack
Python 3.10+, Pandas, NumPy, Matplotlib, Oracle Database / SQL Developer, Power BI Desktop, CSV, Git.

## Project workflow
Raw CSV → Python cleaning → validation → EDA and charts → Oracle staging/dimensions/fact → Power BI model and dashboard → business recommendations.

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python python/clean_data.py
python python/validation.py
python python/exploratory_analysis.py
```
The raw sample CSV is included at `data/raw/sales_raw.csv`. `python/generate_data.py` documents the deterministic generation entry point; use the included CSV as the reproducible input dataset.

## Outputs
- `data/processed/sales_clean.csv`: cleaned transaction data and calculated columns.
- `data/processed/data_quality_report.csv`: row-level cleaning summary.
- `reports/`: KPI summaries, EDA report and category/region/product summaries.
- `visualizations/`: generated Matplotlib charts.

## Oracle setup
Open Oracle SQL Developer and connect to your own schema. Run scripts in order: `sql/01_create_schema.sql`, create/import `STG_SALES` using the CSV Import Wizard, then follow `sql/02_load_data.sql`. Finally run queries in `sql/03_analysis_queries.sql`. The SQL scripts are Oracle-specific; an Oracle database connection is required to execute them. Do not commit database passwords.

## Power BI
Import `data/processed/sales_clean.csv` for a simple single-table report, or import the Oracle star-schema tables after loading. For the recommended star schema, create one-to-many relationships from each dimension to FactSales. Follow `powerbi/POWERBI_GUIDE.md` and paste measures from `powerbi/DAX_MEASURES.md`.

## Dashboard pages
1. Executive Overview: KPI cards, monthly trend, category/region breakdown, top products and slicers.
2. Product Performance: top products, product ranking, category comparison and product table.
3. Regional & Discount Analysis: region comparison, discount metrics and monthly regional trends.

## Limitations
A `.pbix` file is not included; Power BI Desktop is a separate application and the dashboard must be assembled using the supplied guide and measures. Oracle scripts are provided but require an Oracle instance for execution.

## Future improvements
Connect to live retail data, add forecasting, customer segmentation, row-level security, automated refresh and a deployed Power BI Service report.
