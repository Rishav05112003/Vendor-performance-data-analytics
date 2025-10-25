// ...existing code...
# Vendor Performance Data Analytics

Lightweight analytics project that ingests procurement and sales data from a local SQLite database, builds an aggregated vendor-level summary and runs exploratory and vendor-performance analyses to surface procurement insights (top vendors, product profitability, stock turn, unsold capital, order-size pricing effect, and hypothesis tests on margins).

## What’s in this repo
- Notebooks
  - Exploratory data analysis.ipynb — builds the aggregated table vendor_sales_summary from inventory.db (tables used: purchases, purchase_prices, vendor_invoice, sales). Calculates GrossProfit, ProfitMargin, StockTurnover, SalestoPurchaseRatio and persists vendor_sales_summary to the DB.
  - Vendor_performance_analysis.ipynb — loads vendor_sales_summary and performs EDA, visualizations and statistical checks: histograms, boxplots, correlation heatmap, Pareto vendor contribution, order-size vs unit price, unsold inventory calculation, confidence intervals and t-tests.
- SQLite DB: inventory.db (source tables: purchases, purchase_prices, vendor_invoice, sales)
- (Placeholders) src/ scripts can be added to reproduce notebook steps as scripts.

## Expected/observed schema (from notebooks)
Essential columns (after aggregation):
- VendorNumber, VendorName
- Brand, Description
- PurchasePrice, ActualPrice, Volume
- TotalPurchaseQuantity, TotalPurchaseDollars
- TotalSalesQuantity, TotalSalesDollars, TotalSalesPrice, TotalExciseTax
- FreightCost
- GrossProfit, ProfitMargin
- StockTurnover (TotalSalesQuantity / TotalPurchaseQuantity)
- SalestoPurchaseRatio (TotalSalesDollars / TotalPurchaseDollars)
- UnsoldInventoryValue (derived in analysis)

Notes: some columns in the notebooks contain typos (e.g., ProftiMargin, StockMargin) — standardize names to avoid runtime errors.

## Quick start (Windows)
1. Create & activate environment:
   - python -m venv .venv
   - .venv\Scripts\activate
2. Install dependencies (add these to requirements.txt):
   - pandas, numpy, matplotlib, seaborn, plotly, scikit-learn, scipy, jupyterlab
   - pip install pandas numpy matplotlib seaborn plotly scikit-learn scipy jupyterlab
3. Open notebooks:
   - jupyter lab
4. Or run analysis steps programmatically:
   - ensure inventory.db is in the repo root or update connection path in notebooks
   - run the notebooks or convert them to scripts (nbconvert) and run under the activated venv

## Reproducible pipeline (recommended)
1. Ingest raw CSV/Parquet or connect to source DB.
2. Run a script/notebook that:
   - validates and normalizes schemas (dates, types)
   - deduplicates and fills NaNs
   - aggregates tables into vendor_sales_summary
   - persists the result (SQLite table or Parquet)
3. Run analysis notebook(s) against the persisted vendor_sales_summary.

## Key findings / analysis covered
- Distribution and outlier detection across KPIs
- Top vendors and brands by sales and purchase contribution (Pareto)
- Brands with low sales but high margin (candidates for targeted promotion)
- Effect of order size on unit purchase price (qcut buckets)
- Vendors with low stock turnover and capital locked in unsold inventory
- Confidence intervals and t-test comparing profit margins between top vs low-selling vendors

## Known issues & suggested fixes
- Standardize column names: notebooks use both ProfitMargin and ProftiMargin — rename consistently.
- SQL CREATE statements in notebooks define some ambiguous types (e.g., Brand INT) and missing types for Volume — align types to actual data (Brand/Description should be TEXT).
- Protect against division by zero when computing ratios (check TotalPurchaseDollars / TotalPurchaseQuantity).
- Add robust null handling before aggregations to avoid -Inf or NaN margins.
- Move long SQL queries to smaller, indexed joins or incremental ETL steps if DB becomes large.

## Next steps / improvements
- Add a requirements.txt and small run scripts (src/preprocess.py, src/aggregate.py, src/report.py).
- Add unit tests (pytest) for aggregation/metric functions.
- Build a simple interactive dashboard (Plotly Dash or Streamlit) for procurement users.
- Implement caching or incremental aggregation for large datasets.

## License & contact
MIT — maintainers: procurement-analytics@example.com
// ...existing code...