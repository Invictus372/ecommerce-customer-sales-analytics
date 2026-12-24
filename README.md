# E-Commerce Sales & Profitability Analytics

An interactive business intelligence dashboard built using **Python, Streamlit, Pandas and Plotly**, supported by SQL-based business analysis and a documented synthetic dataset.

The project explores sales performance, profitability, product trends, regional performance and sales-channel contribution using 6,000 synthetic order-line records covering 2023–2025.

## Project Structure

```text
ecommerce-customer-sales-analytics/
│
├── dashboard/
│   ├── app.py
│   ├── ecommerce_sales.csv
│   └── requirements.txt
│
├── sql/
│   └── analysis_queries.sql
│
├── docs/
│   ├── data_dictionary.csv
│   └── powerbi_dax_measures.txt
│
├── notebooks/
│   └── Superstore_Exploratory_Analysis.ipynb
│
├── screenshots/
│   ├── dashboard_preview.png
│   ├── dashboard_analysis.png
│   └── dashboard_details.png
│
├── README.md
└── .gitignore
```

## Technologies Used

- Python
- Pandas and NumPy
- Streamlit
- Plotly
- MySQL 8+
- SQL
- Power BI and DAX

## Dashboard Features

- Interactive filters for date range, region, product category and sales channel.
- KPI cards displaying Net Sales, Total Profit, Profit Margin, Orders and Units Sold.
- Monthly sales and profit trends.
- Category-wise sales and profitability analysis.
- Regional sales performance comparison.
- Sales-channel contribution analysis.
- Top 10 products by net sales.
- Discount versus profitability analysis.
- Filtered transaction table with CSV download functionality.

## Dashboard Preview

### 1. Dashboard Overview

![Dashboard Overview](screenshots/dashboard_preview.png)

### 2. Regional and Product Analysis

![Regional and Product Analysis](screenshots/dashboard_analysis.png)

### 3. Discount and Transaction Analysis

![Discount and Transaction Analysis](screenshots/dashboard_details.png)

## Dataset

The dashboard uses a synthetic dataset containing:

- 6,000 order-line records.
- Transaction dates from 2023 to 2025.
- Customer and order identifiers.
- Product categories and subcategories.
- Regional and state information.
- Quantity, pricing, discounts, sales and profit.
- Sales-channel information.

Refer to `docs/data_dictionary.csv` for field definitions and data types.

## Installation and Setup

### Prerequisites

- Python 3.10 or newer.
- Git.
- PowerShell or another terminal.

### 1. Clone the repository

```bash
git clone https://github.com/Invictus372/ecommerce-customer-sales-analytics.git
```

### 2. Navigate to the project directory

```bash
cd ecommerce-customer-sales-analytics
```

### 3. Create a virtual environment

```bash
py -m venv .venv
```

### 4. Activate the environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r dashboard/requirements.txt
```

### 6. Launch the dashboard

```bash
cd dashboard
streamlit run app.py
```

The dashboard should open automatically in your browser, usually at:

`http://localhost:8501`

## SQL Analysis

The SQL scripts are available in:

`sql/analysis_queries.sql`

To execute the analysis:

1. Open MySQL Workbench.
2. Execute the database and table creation statements.
3. Import `dashboard/ecommerce_sales.csv` into the created table.
4. Execute the SQL queries.

The queries cover:

- Monthly sales and profit performance.
- Category-wise profitability.
- Regional sales performance.
- Top-performing products.
- Sales-channel contribution.

## Business Questions Explored

1. Which product categories contribute the most to sales and profit?
2. Which regions generate stronger profitability?
3. How does discounting relate to profit margins?
4. Which sales channels contribute the most orders?
5. Which products generate high sales but relatively weak profitability?

## Project Findings

Analysis of the 6,000 synthetic order-line records revealed the following insights:

- **Technology led in revenue:** Generated approximately 3.99 million in net sales, with a profit margin of 25.65%.
- **Office Supplies had the highest profitability:** Recorded a profit margin of 47.27%, despite generating lower overall sales.
- **Furniture showed moderate profitability:** Generated approximately 2.05 million in net sales with a profit margin of 31.88%.
- **Revenue and profitability differed across categories:** Technology generated the highest sales, while Office Supplies achieved the highest profit margin.
- **Discount impact:** Discount-versus-profit analysis was included to examine the relationship between discount levels and profitability.

These findings illustrate how revenue contribution and profit margins can provide different perspectives on business performance.

## Data Disclosure

The dataset used in this project is synthetic and was generated for educational and portfolio purposes.

The results are illustrative and should not be interpreted as findings from an actual retail business.
