-- 01 Total net sales
SELECT SUM(NetSales) AS Total_Net_Sales FROM FactSales;
-- 02 Gross sales
SELECT SUM(GrossSales) AS Gross_Sales FROM FactSales;
-- 03 Total discount
SELECT SUM(DiscountAmount) AS Total_Discount FROM FactSales;
-- 04 Number of orders
SELECT COUNT(DISTINCT OrderID) AS Total_Orders FROM FactSales;
-- 05 Units sold
SELECT SUM(Quantity) AS Units_Sold FROM FactSales;
-- 06 Average order value
SELECT SUM(NetSales)/COUNT(DISTINCT OrderID) AS Average_Order_Value FROM FactSales;
-- 07 Monthly sales
SELECT d.CalendarYear,d.CalendarMonth,d.MonthName,SUM(f.NetSales) NetSales
FROM FactSales f JOIN DimDate d ON d.DateKey=f.DateKey
GROUP BY d.CalendarYear,d.CalendarMonth,d.MonthName ORDER BY 1,2;
-- 08 Quarterly sales
SELECT d.CalendarYear,d.QuarterName,SUM(f.NetSales) NetSales FROM FactSales f
JOIN DimDate d ON d.DateKey=f.DateKey GROUP BY d.CalendarYear,d.QuarterName ORDER BY 1,2;
-- 09 Sales by category
SELECT p.Category,SUM(f.NetSales) NetSales FROM FactSales f JOIN DimProduct p ON p.ProductKey=f.ProductKey GROUP BY p.Category ORDER BY 2 DESC;
-- 10 Sales by region
SELECT r.RegionName,SUM(f.NetSales) NetSales FROM FactSales f JOIN DimRegion r ON r.RegionKey=f.RegionKey GROUP BY r.RegionName ORDER BY 2 DESC;
-- 11 Top 10 products
SELECT * FROM (SELECT p.ProductName,SUM(f.NetSales) NetSales FROM FactSales f JOIN DimProduct p ON p.ProductKey=f.ProductKey GROUP BY p.ProductName ORDER BY 2 DESC) WHERE ROWNUM<=10;
-- 12 Bottom 10 products
SELECT * FROM (SELECT p.ProductName,SUM(f.NetSales) NetSales FROM FactSales f JOIN DimProduct p ON p.ProductKey=f.ProductKey GROUP BY p.ProductName ORDER BY 2) WHERE ROWNUM<=10;
-- 13 Best-performing region
SELECT r.RegionName,SUM(f.NetSales) NetSales FROM FactSales f JOIN DimRegion r ON r.RegionKey=f.RegionKey GROUP BY r.RegionName ORDER BY 2 DESC FETCH FIRST 1 ROW ONLY;
-- 14 Category revenue percentage
SELECT p.Category,SUM(f.NetSales) NetSales,ROUND(100*SUM(f.NetSales)/SUM(SUM(f.NetSales)) OVER(),2) Revenue_Percent
FROM FactSales f JOIN DimProduct p ON p.ProductKey=f.ProductKey GROUP BY p.Category;
-- 15 Month-over-month comparison
WITH m AS (SELECT d.CalendarYear,d.CalendarMonth,SUM(f.NetSales) Sales FROM FactSales f JOIN DimDate d ON d.DateKey=f.DateKey GROUP BY d.CalendarYear,d.CalendarMonth)
SELECT CalendarYear,CalendarMonth,Sales,LAG(Sales) OVER(ORDER BY CalendarYear,CalendarMonth) Previous_Month,
Sales-LAG(Sales) OVER(ORDER BY CalendarYear,CalendarMonth) Change FROM m;
-- 16 Running total
SELECT d.FullDate,SUM(f.NetSales) DailySales,SUM(SUM(f.NetSales)) OVER(ORDER BY d.FullDate) RunningSales
FROM FactSales f JOIN DimDate d ON d.DateKey=f.DateKey GROUP BY d.FullDate ORDER BY d.FullDate;
-- 17 Product ranking
SELECT p.ProductName,SUM(f.NetSales) Sales,DENSE_RANK() OVER(ORDER BY SUM(f.NetSales) DESC) SalesRank
FROM FactSales f JOIN DimProduct p ON p.ProductKey=f.ProductKey GROUP BY p.ProductName;
-- 18 Discount analysis by category
SELECT p.Category,SUM(f.GrossSales) GrossSales,SUM(f.DiscountAmount) Discounts,
ROUND(100*SUM(f.DiscountAmount)/NULLIF(SUM(f.GrossSales),0),2) DiscountRate
FROM FactSales f JOIN DimProduct p ON p.ProductKey=f.ProductKey GROUP BY p.Category;
-- 19 Customer-level sales
SELECT c.CustomerID,c.CustomerName,SUM(f.NetSales) NetSales,COUNT(DISTINCT f.OrderID) Orders
FROM FactSales f JOIN DimCustomer c ON c.CustomerKey=f.CustomerKey GROUP BY c.CustomerID,c.CustomerName ORDER BY NetSales DESC;
-- 20 Payment method mix
SELECT PaymentMethod,COUNT(DISTINCT OrderID) Orders,SUM(NetSales) NetSales FROM FactSales GROUP BY PaymentMethod ORDER BY NetSales DESC;
