-- Loading workflow (Oracle SQL Developer):
-- 1. Run 01_create_schema.sql.
-- 2. Use SQL Developer: right-click each target table > Import Data.
-- 3. For a simple student workflow, import dimensions first, then FactSales.
-- 4. Recommended staging approach: import sales_clean.csv into STG_SALES with all columns.
-- 5. Populate dimensions with SELECT DISTINCT from STG_SALES, then populate FactSales
--    by joining staging rows to dimensions. Use TO_DATE(OrderDate,'YYYY-MM-DD').
-- Example staging table:
CREATE TABLE STG_SALES (
 OrderID VARCHAR2(20), OrderDate VARCHAR2(20), CustomerID VARCHAR2(20), CustomerName VARCHAR2(100),
 ProductID VARCHAR2(20), ProductName VARCHAR2(100), Category VARCHAR2(60), Region VARCHAR2(40),
 Quantity NUMBER, UnitPrice NUMBER(12,2), Discount NUMBER(5,4), PaymentMethod VARCHAR2(30),
 GrossSales NUMBER(14,2), DiscountAmount NUMBER(14,2), NetSales NUMBER(14,2),
 Year NUMBER(4), Month NUMBER(2), MonthName VARCHAR2(15), Quarter VARCHAR2(2)
);
-- After importing CSV into STG_SALES:
INSERT INTO DimProduct (ProductID,ProductName,Category)
SELECT DISTINCT ProductID,ProductName,Category FROM STG_SALES;
INSERT INTO DimCustomer (CustomerID,CustomerName)
SELECT CustomerID,MAX(CustomerName) FROM STG_SALES GROUP BY CustomerID;
INSERT INTO DimRegion (RegionName)
SELECT DISTINCT Region FROM STG_SALES;
INSERT INTO DimDate (DateKey,FullDate,CalendarYear,CalendarMonth,MonthName,QuarterName)
SELECT DISTINCT TO_NUMBER(TO_CHAR(TO_DATE(OrderDate,'YYYY-MM-DD'),'YYYYMMDD')),
 TO_DATE(OrderDate,'YYYY-MM-DD'), Year, Month, MonthName, Quarter FROM STG_SALES;
INSERT INTO FactSales (OrderID,ProductKey,CustomerKey,RegionKey,DateKey,Quantity,UnitPrice,DiscountRate,GrossSales,DiscountAmount,NetSales,PaymentMethod)
SELECT s.OrderID,p.ProductKey,c.CustomerKey,r.RegionKey,
 TO_NUMBER(TO_CHAR(TO_DATE(s.OrderDate,'YYYY-MM-DD'),'YYYYMMDD')),
 s.Quantity,s.UnitPrice,s.Discount,s.GrossSales,s.DiscountAmount,s.NetSales,s.PaymentMethod
FROM STG_SALES s JOIN DimProduct p ON p.ProductID=s.ProductID
JOIN DimCustomer c ON c.CustomerID=s.CustomerID
JOIN DimRegion r ON r.RegionName=s.Region;
COMMIT;
