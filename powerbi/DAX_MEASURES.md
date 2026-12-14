# Power BI DAX Measures
Assume the imported fact table is named `FactSales`. For a flat CSV model, replace `FactSales` with the CSV table name.

```DAX
Total Sales = SUM(FactSales[NetSales])
Gross Sales = SUM(FactSales[GrossSales])
Total Discount = SUM(FactSales[DiscountAmount])
Total Orders = DISTINCTCOUNT(FactSales[OrderID])
Total Quantity = SUM(FactSales[Quantity])
Average Order Value = DIVIDE([Total Sales], [Total Orders])
Discount Rate = DIVIDE([Total Discount], [Gross Sales])
Previous Month Sales = CALCULATE([Total Sales], DATEADD(DimDate[FullDate], -1, MONTH))
Month-over-Month Growth = DIVIDE([Total Sales]-[Previous Month Sales], [Previous Month Sales])
Previous Year Sales = CALCULATE([Total Sales], SAMEPERIODLASTYEAR(DimDate[FullDate]))
Year-over-Year Growth = DIVIDE([Total Sales]-[Previous Year Sales], [Previous Year Sales])
Top Product Sales = MAXX(VALUES(DimProduct[ProductName]), [Total Sales])
```
`DATEADD` and `SAMEPERIODLASTYEAR` require a continuous, marked date table related to the fact table. Format sales measures as INR and rates as percentages.
