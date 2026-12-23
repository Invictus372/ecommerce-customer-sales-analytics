-- MySQL 8+ : create database and table
CREATE DATABASE IF NOT EXISTS portfolio_ecommerce;
USE portfolio_ecommerce;

CREATE TABLE ecommerce_sales (
  OrderID VARCHAR(20) PRIMARY KEY,
  OrderDate DATE,
  CustomerID VARCHAR(20),
  Region VARCHAR(30),
  State VARCHAR(50),
  Category VARCHAR(40),
  SubCategory VARCHAR(50),
  Product VARCHAR(80),
  Quantity INT,
  UnitPrice DECIMAL(12,2),
  DiscountRate DECIMAL(5,2),
  GrossSales DECIMAL(12,2),
  DiscountAmount DECIMAL(12,2),
  Cost DECIMAL(12,2),
  Profit DECIMAL(12,2),
  SalesChannel VARCHAR(20)
);

-- After importing ecommerce_sales.csv with MySQL Workbench's Table Data Import Wizard:
-- 1. Monthly sales and profit
SELECT DATE_FORMAT(OrderDate, '%Y-%m') AS month,
       ROUND(SUM(GrossSales - DiscountAmount),2) AS net_sales,
       ROUND(SUM(Profit),2) AS profit
FROM ecommerce_sales GROUP BY month ORDER BY month;

-- 2. Category performance
SELECT Category, ROUND(SUM(GrossSales - DiscountAmount),2) AS net_sales,
       ROUND(SUM(Profit),2) AS profit,
       ROUND(SUM(Profit)/NULLIF(SUM(GrossSales-DiscountAmount),0)*100,2) AS margin_pct
FROM ecommerce_sales GROUP BY Category ORDER BY net_sales DESC;

-- 3. Regional performance
SELECT Region, State, ROUND(SUM(GrossSales-DiscountAmount),2) AS net_sales,
       ROUND(SUM(Profit),2) AS profit
FROM ecommerce_sales GROUP BY Region, State ORDER BY net_sales DESC;

-- 4. Top products
SELECT Product, SUM(Quantity) AS units,
       ROUND(SUM(GrossSales-DiscountAmount),2) AS net_sales,
       ROUND(SUM(Profit),2) AS profit
FROM ecommerce_sales GROUP BY Product ORDER BY net_sales DESC LIMIT 10;

-- 5. Channel mix
SELECT SalesChannel, COUNT(DISTINCT OrderID) AS orders,
       ROUND(SUM(GrossSales-DiscountAmount),2) AS net_sales
FROM ecommerce_sales GROUP BY SalesChannel;
