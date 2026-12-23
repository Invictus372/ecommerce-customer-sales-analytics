# E-Commerce Sales & Profitability Analytics

An interactive, portfolio-ready dashboard built with **Python, Streamlit, Pandas and Plotly**, supported by SQL analysis queries and a documented synthetic dataset.

## What is included
- `app.py` – complete interactive dashboard application
- `ecommerce_sales.csv` – 6,000 synthetic order-line records (2023–2025)
- `analysis_queries.sql` – MySQL 8+ business analysis queries
- `data_dictionary.csv` – field definitions and data types
- `requirements.txt` – Python dependencies

## Dashboard features
- Interactive filters for date range, region, product category and sales channel
- KPI cards: Net Sales, Total Profit, Profit Margin, Orders and Units Sold
- Monthly sales and profit trend
- Sales and profit by category
- Regional sales performance
- Order mix by sales channel
- Top 10 products by net sales
- Discount vs profitability analysis
- Filtered transaction table and CSV download

## Run locally (Windows)
1. Install Python 3.10 or newer.
2. Extract this project folder.
3. Open PowerShell in this folder.
4. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

6. Launch the dashboard:

   ```powershell
   streamlit run app.py
   ```

7. Streamlit will open the dashboard in your browser, usually at `http://localhost:8501`.

## SQL analysis
Open `analysis_queries.sql` in MySQL Workbench. Create the database/table, import `ecommerce_sales.csv`, and run the included queries for monthly performance, category profitability, regional results, top products and sales-channel mix.

## Suggested business questions
1. Which category contributes the most net sales and profit?
2. Which region has the strongest profit margin?
3. How does discount level relate to profit?
4. Which sales channel contributes the most orders?
5. Which products have high sales but relatively weak profitability?

## Important data and portfolio disclosure
The dataset is **synthetic** and was generated for this portfolio project. Do not describe it as confidential company data or claim that the findings represent a real retailer. Before listing this as a completed project on a resume, run the app, inspect the charts, calculate and write 3–5 findings from the displayed results, and save dashboard screenshots.

## Suggested resume entry (use after running and validating)
**E-Commerce Sales & Profitability Analytics Dashboard | Python, SQL, Streamlit, Plotly**
- Built an interactive BI dashboard with date, region, category and channel filters to monitor sales, profit, margin and order trends.
- Analyzed category, regional, product and channel performance using 6,000 synthetic transaction records and SQL queries.
- Added discount-profit analysis and downloadable filtered transaction data.
