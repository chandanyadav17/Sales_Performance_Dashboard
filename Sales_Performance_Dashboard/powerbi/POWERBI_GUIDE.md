# Power BI Build Guide

## Data model
Recommended star schema: FactSales joins to DimProduct, DimCustomer, DimRegion and DimDate using integer surrogate keys. Use one-to-many, single-direction relationships from dimensions to fact. Mark DimDate as the date table. For a quick first dashboard, import `sales_clean.csv` directly and use its Year/Month/MonthName columns.

## Page 1 — Executive Overview
- Six cards: Total Sales, Gross Sales, Total Discount, Total Orders, Total Quantity, Average Order Value.
- Line chart: MonthName/FullDate on axis, Total Sales as value; sort MonthName by Month if using a single year.
- Bar chart: Category by Total Sales.
- Bar/map-style chart: Region by Total Sales.
- Top 5 product bar chart with visual-level Top N filter.
- Slicers: Year, Region, Category, PaymentMethod.

## Page 2 — Product Performance
- Top 10 products by Total Sales; separate Top 10 by Total Quantity.
- Matrix with Category, ProductName, Total Sales, Total Quantity and Average Selling Price.
- Scatter chart: Total Quantity vs Total Sales, product as details.

## Page 3 — Regional & Discount Analysis
- Region sales bar chart; monthly sales by region line chart.
- Discount amount by category; Discount Rate card.
- Scatter chart: DiscountAmount vs NetSales, category as legend.

## Formatting
Use a consistent navy/teal/white palette, INR currency formatting, clear titles, restrained gridlines, meaningful tooltips and synced slicers. Add a note that the dataset is synthetic. Save the report as `Sales_Performance_Dashboard.pbix` after building it in Power BI Desktop.
